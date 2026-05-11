from django.contrib.auth.models import User
from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

# Create your models here.
class Man(models.Model):
    name  = models.CharField(max_length=264,unique=True)
    cost  = models.DecimalField(max_digits=10, decimal_places=2)
    descriptions = models.TextField()
    image = models.TextField()
    def __str__(self):
        return self.name
class Woman(models.Model):
    name  = models.CharField(max_length=264,unique=True)
    cost  = models.DecimalField(max_digits=10, decimal_places=2)
    descriptions = models.TextField()
    image = models.TextField()
    def __str__(self):
        return self.name
class Phukien(models.Model):
    name  = models.CharField(max_length=264,unique=True)
    cost  = models.DecimalField(max_digits=10, decimal_places=2)
    descriptions = models.TextField()
    image = models.TextField()
    def __str__(self):
        return self.name
class About(models.Model):
    name  = models.CharField(max_length=264,unique=True)
    description  = models.CharField(max_length=500,unique=True)
    image = models.TextField()
    def __str__(self):
        return self.name
class Football(models.Model):
    name  = models.CharField(max_length=264,unique=True)
    cost  = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.TextField()
    def __str__(self):
        return self.name
class Tennis(models.Model):
    name  = models.CharField(max_length=264,unique=True)
    cost  = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.TextField()
    def __str__(self):
        return self.name
class Jacket(models.Model):
    name  = models.CharField(max_length=264,unique=True)
    cost  = models.DecimalField(max_digits=10, decimal_places=2)
    descriptions = models.TextField()
    image = models.TextField()
    def __str__(self):
        return self.name
# Lưu trữ đơn hàng
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Đang xử lý'),
        ('completed', 'Đã nhận'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"

# Lưu trữ từng sản phẩm trong đơn
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    content_type = models.CharField(max_length=20)  # 'man', 'woman', 'jacket', ...
    object_id = models.PositiveIntegerField()       # id của sản phẩm
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='orders/')
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    reviewed = models.BooleanField(default=False)  # đã đánh giá hay chưa
    rating = models.PositiveIntegerField(null=True, blank=True)
    review = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} x {self.quantity}"