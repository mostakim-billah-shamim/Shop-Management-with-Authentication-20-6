from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):
    user_type=[
        ('admin', 'Admin'),
        ('customer', 'Customer')
    ]
    user_type= models.CharField(max_length=60, choices=user_type, null=True)

    def __str__(self):
        return self.username
    

class CategoryModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.name



class ProductModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE, null=True)
    price = models.FloatField(null=True)
    description = models.TextField(null=True)
    image = models.ImageField(upload_to='media/products', null=True)
    time = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.name










# Create your models here.
