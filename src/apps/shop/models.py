from django.db import models
from apps.users.models import User


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    icon = models.ImageField(upload_to='categories/')

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_count = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class Savatcha(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.user.first_name} - {self.product.name_uz}"


class BuyurtmaStatus(models.TextChoices):
    NEW = 'new', 'Yangi'
    IN_PROGRESS = 'in_progress', 'Proggressda'
    COMPLATED = 'completed', 'Boldi'
    CANCELLED = 'cancelled', 'Otmen qilindi'

class Buyurtma(models.Model):    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_price = models.IntegerField(default=0)
    address = models.CharField(max_length=500)
    status = models.CharField(max_length=20, choices=BuyurtmaStatus.choices, default=BuyurtmaStatus.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id}"

class BuyurtmaItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    order = models.ForeignKey(Buyurtma, on_delete=models.CASCADE, related_name='items')
    amount = models.IntegerField(default=0)
    total_price = models.IntegerField(default=0)

    def __str__(self):
        return self.product.name

class Favourite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favourites")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="favourited_by")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}"