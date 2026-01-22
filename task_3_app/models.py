from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class User(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_premium = models.BooleanField(null=True)
    address = models.CharField(max_length=200, blank=True, null=True)
    profile_picture = models.ImageField(null=True)

class Rating(models.Model):
    user = models.ForeignKey("User", on_delete=models.SET_NULL, related_name="ratings", null=True)
    product = models.ForeignKey("Product", on_delete=models.SET_NULL, related_name="ratings", null=True)
    rate = models.DecimalField(max_digits=2, decimal_places=1, validators=[MinValueValidator(0.0), MaxValueValidator(5.0)])

class Product(models.Model):
    title = models.CharField(max_length=200, null=True)
    describtion = models.TextField(max_length=2000, null=True)
    price = models.IntegerField(null=True)
    p_features = models.ManyToManyField("P_feature", related_name="products")
    p_specifications = models.ManyToManyField("P_specification", related_name="products")
    category = models.ForeignKey("Category", on_delete=models.SET_NULL, related_name="products", null=True)
    image = models.ImageField(null=True)

    @property
    def average_rating(self):
        counter = 0
        rating_sum = 0
        for rating in self.ratings.all():
            rating_sum += rating.rate
            counter += 1
        return round((rating_sum / counter) * 2) / 2

    def __str__(self):
        return self.title

class P_feature(models.Model):
    title = models.CharField(max_length=800, null=True)

    def __str__(self):
        return self.title[0:20] + "..."

class P_specification(models.Model):
    title = models.CharField(max_length=200, null=True)
    value = models.CharField(max_length=200, null=True)

    def __str__(self):
        return f"{self.title} : {self.value}"

class Category(models.Model):
    title = models.CharField(max_length=200, null=True)

class Comment(models.Model):
    user = models.ForeignKey("User", on_delete=models.SET_NULL, related_name="comments", null=True)
    product = models.ForeignKey("Product", on_delete=models.SET_NULL, related_name="comments", null=True)
    body = models.TextField(max_length=2000)
    date = models.DateTimeField(auto_now_add=True)
    rate = models.DecimalField(max_digits=2, decimal_places=1, validators=[MinValueValidator(0.0), MaxValueValidator(5.0)])

class Cart(models.Model):
    user = models.ForeignKey("User", on_delete=models.SET_NULL, related_name="carts", null=True)
    product = models.ForeignKey("Product", on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(validators=[MinValueValidator(1)])

    @property
    def total(self):
        if self.product:
            return self.product.price * self.quantity
        return 0

    def __str__(self):
        return self.product.title if self.product else f"Cart #{self.pk} (no product)"

class Order(models.Model):
    Status = [
        ('0','Delivered'),
        ('1','Processing'),
        ('2','Pending'),
    ]

    user = models.ForeignKey("User", on_delete=models.SET_NULL, related_name="orders", null=True)
    cart = models.ManyToManyField("Cart")
    date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=1 ,choices=Status , null=True)

class Wishlist(models.Model):
    user = models.ForeignKey("User", on_delete=models.SET_NULL, related_name="wishlists", null=True)
    products = models.ManyToManyField("Product")