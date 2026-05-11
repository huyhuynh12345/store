from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from django.contrib.auth.models import User
from django.db.models import Sum

from first_app.models import Man, Woman, Phukien, About, Football, Tennis, Jacket, Order, OrderItem


class ManAdmin(admin.ModelAdmin):
    fields = ['name', 'image', 'cost', 'descriptions']
    list_display = ('name', 'descriptions', 'image')
    list_filter = ('name',)
    search_fields = ('name',)
    list_editable = ('descriptions',)


class WomanAdmin(admin.ModelAdmin):
    fields = ['name', 'image', 'cost', 'descriptions']
    list_display = ('name', 'descriptions', 'image')
    list_filter = ('name',)
    search_fields = ('name',)
    list_editable = ('descriptions',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('name', 'content_type', 'object_id', 'cost', 'quantity', 'rating', 'review')


class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'user__email', 'items__name')
    list_editable = ('status',)
    date_hierarchy = 'created_at'
    inlines = [OrderItemInline]


class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'cost', 'quantity', 'reviewed', 'rating')
    list_filter = ('reviewed', 'rating')
    search_fields = ('name', 'order__user__username', 'order__user__email')


class StoreUserAdmin(DefaultUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'orders_count', 'total_paid')
    search_fields = ('username', 'email', 'first_name', 'last_name')

    @admin.display(description='Số đơn hàng')
    def orders_count(self, obj):
        return obj.order_set.count()

    @admin.display(description='Số tiền đã thanh toán')
    def total_paid(self, obj):
        total = obj.order_set.aggregate(total=Sum('total_price'))['total']
        return total or 0


try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

admin.site.register(User, StoreUserAdmin)
admin.site.register(Man, ManAdmin)
admin.site.register(Woman, WomanAdmin)
admin.site.register(Phukien)
admin.site.register(About)
admin.site.register(Football)
admin.site.register(Tennis)
admin.site.register(Jacket)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem, OrderItemAdmin)
