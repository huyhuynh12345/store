from django.contrib import admin
from django.urls import path, include
from first_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),   # gọi view index
    path('shop',views.shop,name='shop'),
    path('men',views.men,name='men'),
    path('woman',views.woman,name='woman'),
    path('phukien',views.phukien,name='phukien'),
    path('about',views.about,name='about'),
    path('pages/', include('first_app.urls')),
    path('sports/', include('first_app.urlss')),
    path("men_details/<int:pk>/", views.men_details, name="men_details"),
    path("woman_details/<int:pk>/", views.woman_details, name="woman_details"),
    path("phukien_details/<int:pk>/", views.phukien_details, name="phukien_details"),
    path('thanks',views.thanks,name='thanks'),
    path('buy',views.buy,name='buy'),
    path('cart/', views.cart, name='cart'),
    path('add_to_cart/<str:model_name>/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<str:model_name>/<int:product_id>/', views.remove, name='remove'),
    path('jacket', views.jacket, name='jacket'),
    path("jacket_details/<int:pk>/", views.jacket_details, name="jacket_details"),
    path('my_orders/', views.my_orders, name='my_orders'),
    path('review-item/<int:item_id>/', views.review_item, name='review_item'),
    path('reset_orders/', views.reset_orders, name='reset_orders'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('ho-tro-khach-hang/', views.customer_support, name='customer_support'),
    path('phuong-thuc-thanh-toan/', views.payment_methods, name='payment_methods'),
    path('member_offers/', views.member_offers, name='member_offers'),

]
