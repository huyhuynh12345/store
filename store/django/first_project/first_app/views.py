from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils.http import url_has_allowed_host_and_scheme
from django.http import HttpResponse
from django.views.decorators.http import require_POST
from django.contrib.contenttypes.models import ContentType

from first_app.models import Man, Woman, Phukien, About, Football, Tennis, Jacket, Order, OrderItem
from django.shortcuts import render, redirect, get_object_or_404
from .cart import Cart
# Create your views here.
def index(request):
    return render(request,'index.html')
def shop(request):
    return render(request,'shop.html')


def men(request):
    accMans = Man.objects.all()
    return render(request, 'men.html', {'accMans': accMans})


def men_details(request, pk):
    accMan = get_object_or_404(Man, pk=pk)  # lấy sản phẩm chính
    accMans = Man.objects.exclude(pk=pk)[:4]  # lấy thêm 4 sp khác để "xem thêm"

    dic = {
        'title': 'Man',
        'accMan': accMan,
        'accMans': accMans,
    }
    return render(request, 'men_details.html', dic)
def jacket(request):
    accJackets = Jacket.objects.all()
    return render(request, 'jacket.html', {'accJackets': accJackets})


def jacket_details(request, pk):
    accJacket = get_object_or_404(Jacket, pk=pk)  # lấy sản phẩm chính
    accJackets = Jacket.objects.exclude(pk=pk)[:4]  # lấy thêm 4 sp khác để "xem thêm"

    dic = {
        'title': 'Jacket',
        'accJacket': accJacket,
        'accJackets': accJackets,
    }
    return render(request, 'jacket_details.html', dic)
def woman(request):
    accWomans = Woman.objects.all()
    return render(request, 'woman.html', {'accWomans': accWomans})
def woman_details(request, pk):
    accWoman = get_object_or_404(Woman, pk=pk)  # lấy sản phẩm chính
    accWomans = Woman.objects.exclude(pk=pk)[:4]  # lấy thêm 4 sp khác để "xem thêm"

    dic = {
        'title': 'Woman',
        'accWoman': accWoman,
        'accWomans': accWomans,
    }
    return render(request, 'woman_details.html', dic)
def phukien(request):
    accPhukiens = Phukien.objects.all()
    return render(request,'phukien.html',{'accPhukiens': accPhukiens})

def phukien_details(request, pk):
    accPhukien = get_object_or_404(Phukien, pk=pk)
    accPhukiens = Phukien.objects.exclude(pk=pk)[:4]
    dic = {
        'title': 'Woman',
        'accPhukien': accPhukien,
        'accPhukiens': accPhukiens,
    }
    return render(request, 'phukien_details.html', dic)
def about(request):
    accAbout = About.objects.all()
    dic={
        'tittle':'About',
        'accAbout':accAbout
    }
    return render(request,'about.html',context=dic)
def football(request):
    accFootball = Football.objects.all()
    dic={

        'tittle':'Football',
        'accFootball':accFootball
    }
    return render(request,'sports/football.html',context=dic)
def tennis(request):
    accTennis = Tennis.objects.all()
    dic={
        'tittle':'Tennis',
        'accTennis':accTennis
    }
    return render(request,'sports/tennis.html',context=dic)
def thanks(request):
    return render(request,'thanks.html')
@login_required(login_url='login')
def buy(request):
    cart_obj = Cart(request)
    cart_items = list(cart_obj)
    total_price = cart_obj.get_total_price()

    if request.method == 'POST':
        # Tạo Order
        order = Order.objects.create(user=request.user, total_price=total_price)
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                content_type=item['model_name'],
                object_id=item['product'].id,
                name=item['name'],
                image=item['product'].image,  # nếu image là ImageField
                cost=item['cost'],
                quantity=item['quantity']
            )
        cart_obj.clear()
        return redirect('thanks')

    # GET → chỉ hiển thị giỏ hàng
    return render(request, 'buy.html', {'cart': cart_items, 'total_price': total_price})


@login_required(login_url='login')
def add_to_cart(request, model_name, product_id):
    model_map = {
        'man': Man,
        'woman': Woman,
        'phukien': Phukien,
        'football': Football,
        'tennis': Tennis,
        'jacket': Jacket,
    }

    model = model_map.get(model_name.lower())
    if not model:
        return redirect('shop')

    product = get_object_or_404(model, pk=product_id)

    cart = Cart(request)
    cart.add(product=product, quantity=1)
    return redirect('cart')




def cart(request):
    cart_obj = Cart(request)  # Cart instance
    cart_items = list(cart_obj)  # __iter__ đã yield dict với product + total_cost + model_name
    total_price = cart_obj.get_total_price()
    return render(request, 'cart.html', {'cart': cart_items,'total_price': total_price,})




def remove(request, model_name, product_id):
    cart = Cart(request)
    key = f"{model_name}_{product_id}"  # đúng format key trong cart
    cart.remove(key)
    return redirect('cart')


@login_required(login_url='login')
def my_orders(request):
    # Lấy tất cả đơn của user
    orders_pending = Order.objects.filter(user=request.user, status='pending')
    orders_completed = Order.objects.filter(user=request.user, status='completed')

    context = {
        'orders_pending': orders_pending,
        'orders_completed': orders_completed,
    }
    return render(request, 'my_orders.html', context)
@require_POST
@login_required
def review_item(request, item_id):
    # Lấy sản phẩm trong đơn
    item = get_object_or_404(OrderItem, id=item_id)

    # Nếu đã đánh giá rồi thì không làm gì
    if item.reviewed:
        return redirect('my_orders')

    # Lấy dữ liệu từ form
    rating = request.POST.get('rating')
    review = request.POST.get('review')

    if rating:
        item.rating = int(rating)
    if review:
        item.review = review

    item.reviewed = True  # đánh dấu đã đánh giá
    item.save()

    return redirect('my_orders')
@login_required(login_url='login')
@require_POST
def reset_orders(request):
    # Xóa tất cả đơn hàng của user hiện tại
    Order.objects.filter(user=request.user).delete()
    return redirect('my_orders')  # quay về trang my_orders
def _get_safe_next_url(request):
    next_url = request.POST.get('next') or request.GET.get('next') or ''
    if next_url and url_has_allowed_host_and_scheme(
        url=next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return next_url
    return None


def login_view(request):
    if request.user.is_authenticated:
        return redirect(_get_safe_next_url(request) or 'index')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect(_get_safe_next_url(request) or 'index')

        messages.error(request, 'Email hoặc mật khẩu không đúng.')

    return render(request, 'login.html', {'next': request.GET.get('next', '')})


def register_view(request):
    if request.user.is_authenticated:
        return redirect(_get_safe_next_url(request) or 'index')

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        terms = request.POST.get('terms')

        if not full_name or not email or not password:
            messages.error(request, 'Vui lòng nhập đầy đủ thông tin.')
        elif not terms:
            messages.error(request, 'Bạn cần đồng ý điều khoản để đăng ký.')
        elif password != confirm_password:
            messages.error(request, 'Mật khẩu nhập lại chưa khớp.')
        elif User.objects.filter(username=email).exists() or User.objects.filter(email=email).exists():
            messages.error(request, 'Email này đã được đăng ký.')
        else:
            parts = full_name.split(maxsplit=1)
            first_name = parts[0]
            last_name = parts[1] if len(parts) > 1 else ''
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
            )
            login(request, user)
            messages.success(request, 'Đăng ký thành công.')
            return redirect(_get_safe_next_url(request) or 'index')

    return render(request, 'register.html', {'next': request.GET.get('next', '')})


@require_POST
def logout_view(request):
    logout(request)
    return redirect('index')


def forgot_password_view(request):
    return render(request, 'forgot_password.html')
def customer_support(request):
    return render(request, 'customer_support.html')


def payment_methods(request):
    return render(request, 'payment_methods.html')
def member_offers(request):
    return render(request, 'member_offers.html')