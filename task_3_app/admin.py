from django.contrib import admin
from .models import Product, User, Category, P_feature, P_specification, Rating, Comment, Cart

# Register your models here.

admin.site.register(Product)
admin.site.register(User)
admin.site.register(Category)
admin.site.register(P_feature)
admin.site.register(P_specification)
admin.site.register(Rating)
admin.site.register(Comment)
admin.site.register(Cart)