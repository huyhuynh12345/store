from django.contrib import admin
from django.contrib.auth.urls import urlpatterns
from django.urls import path, include
app_name = "sports"
from first_app import views

urlpatterns=[
    path('football/', views.football, name='football'),
    path('tennis/', views.tennis, name='tennis'),
]