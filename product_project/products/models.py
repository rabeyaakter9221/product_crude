from django.db import models
from django.contrib.auth.models import AbstractUser

class coustomerUser(AbstractUser):
    city=models.CharField(max_length=100, null=True)
    def __str__(self):
        return self.username

class ProductModel(models.Model):
    name=models.CharField(max_length=100,null=True)
    description=models.TextField(null=True)
    price=models.PositiveIntegerField(null=True)
    product_image=models.ImageField(upload_to="picture", null=True)
    production_date=models.DateField(null=True)
    created_at=models.DateField(auto_now=True)
    def __str__(self):
        return f'{self.name}-{self.description}-{self.price}-{self.product_image}-{self.production_date}-{self.created_at}'

# Create your models here.
