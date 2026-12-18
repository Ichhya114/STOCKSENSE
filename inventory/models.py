from django.db import models

class Category(models.Model):
    category_name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.category_name


class Product(models.Model):
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=50, unique=True)
    current_stock = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=10)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products'
    )

    def __str__(self):
        return f"{self.name} ({self.sku})"

class StockAdjustment(models.Model):
    ADJUSTMENT_TYPES = [
        ('INCREASE', 'Increase'),   
        ('DECREASE', 'Decrease'),  
    ]

    REASON_CHOICES = [
        ('DAMAGED', 'Damaged Products'),
        ('EXPIRED', 'Expired Products'),
        ('LOST', 'Lost or Missing Products'),
        ('CORRECTION', 'Inventory Correction'),
        ('OTHER', 'Other'),
    ]
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='adjustments'
    )
    adjustment_type = models.CharField(
        max_length=10,
        choices=ADJUSTMENT_TYPES
    )
    quantity = models.PositiveIntegerField()
    reason = models.CharField(
        max_length=20,
        choices=REASON_CHOICES
    )
    notes = models.TextField(blank=True)
    previous_stock = models.IntegerField()
    new_stock = models.IntegerField()
    adjustment_date = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return f"{self.adjustment_type} - {self.product.name} ({self.quantity})"