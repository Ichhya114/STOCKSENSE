from django.contrib import admin
from .models import Category, Product, StockAdjustment

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(StockAdjustment)