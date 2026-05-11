from decimal import Decimal, InvalidOperation
from django.conf import settings
from first_app.models import Man, Woman,Phukien,Jacket,Tennis,Football

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1):
        """Thêm sản phẩm (nam hoặc nữ) vào giỏ"""
        model_name = product.__class__.__name__.lower()  # 'man' hoặc 'woman'
        key = f"{model_name}_{product.id}"  # tạo key riêng ví dụ 'man_3' hoặc 'woman_5'

        if key not in self.cart:
            self.cart[key] = {
                'quantity': 0,
                'cost': str(product.cost),
                'name': product.name,
                'image': product.image,
                'model': model_name,
            }
        self.cart[key]['quantity'] += quantity
        self.save()

    def save(self):
        self.session.modified = True

    def remove(self, key):
        """Xóa sản phẩm theo key (man_3 / woman_5)"""
        if key in self.cart:
            del self.cart[key]
            self.save()

    def __iter__(self):
        """Duyệt qua tất cả sản phẩm trong giỏ"""
        cart_items = self.cart.copy()

        man_ids = [k.split('_')[1] for k, v in cart_items.items() if v['model'] == 'man']
        woman_ids = [k.split('_')[1] for k, v in cart_items.items() if v['model'] == 'woman']
        phukien_ids = [k.split('_')[1] for k, v in cart_items.items() if v['model'] == 'phukien']
        jacket_ids = [k.split('_')[1] for k, v in cart_items.items() if v['model'] == 'jacket']
        tennis_ids = [k.split('_')[1] for k, v in cart_items.items() if v['model'] == 'tennis']
        football_ids = [k.split('_')[1] for k, v in cart_items.items() if v['model'] == 'football']
        men = Man.objects.filter(id__in=man_ids)
        women = Woman.objects.filter(id__in=woman_ids)
        phukien=Phukien.objects.filter(id__in=phukien_ids)
        jacket = Jacket.objects.filter(id__in=jacket_ids)
        tennis = Tennis.objects.filter(id__in=tennis_ids)
        football = Football.objects.filter(id__in=football_ids)

        all_products = list(men) + list(women) + list(phukien) +list(jacket)+list(tennis)+list(football)

        for product in all_products:
            model_name = product.__class__.__name__.lower()
            key = f"{model_name}_{product.id}"
            item = cart_items[key]
            item['product'] = product
            item['model_name'] = model_name  # ✅ thêm dòng này
            try:
                item['total_cost'] = Decimal(item['cost']) * item['quantity']
            except (InvalidOperation, ValueError, TypeError):
                item['total_cost'] = Decimal('0.00')
            yield item

    def clear(self):
        self.session[settings.CART_SESSION_ID] = {}
        self.save()

    # Cart class
    def get_total_price(self):
        """Tổng giá trị toàn giỏ"""
        total = Decimal('0.00')
        for item in self.__iter__():  # duyệt qua dict đã có product và total_cost
            total += item['total_cost']
        return total

