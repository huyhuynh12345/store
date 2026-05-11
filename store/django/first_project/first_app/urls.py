from django.contrib import admin
from django.contrib.auth.urls import urlpatterns
from django.urls import path, include
app_name = "pages"
from first_app import views

urlpatterns=[
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('shop/', views.shop, name='shop'),
    path('contact/', views.about, name='contact'),


]