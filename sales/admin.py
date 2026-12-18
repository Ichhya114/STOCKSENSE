from django.contrib import admin
from .models import Purchase, PurchaseItem, Sale, SaleItem

admin.site.register(Purchase)
admin.site.register(PurchaseItem)
admin.site.register(Sale)
admin.site.register(SaleItem)