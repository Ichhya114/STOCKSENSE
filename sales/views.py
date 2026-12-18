
from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.contrib import messages
from decimal import Decimal, InvalidOperation

from .models import Purchase, PurchaseItem, Sale, SaleItem
from suppliers.models import Supplier
from inventory.models import Product


def purchase_list(request):
    if request.method == 'POST':
        supplier_id = request.POST.get('supplier')
        product_ids = request.POST.getlist('product')
        quantities = request.POST.getlist('quantity')
        prices = request.POST.getlist('purchase_price')

        if not supplier_id or not product_ids:
            messages.error(request, 'Please select a supplier and at least one product.')
            return redirect('purchase_list')

        try:
            with transaction.atomic():
                supplier = Supplier.objects.get(id=supplier_id)

                purchase = Purchase.objects.create(
                    supplier=supplier,
                    total_amount=0
                )

                total_amount = 0

                for product_id, quantity, price in zip(product_ids, quantities, prices):
                    quantity = int(quantity)
                    price = float(price)

                    if quantity <= 0 or price < 0:
                        raise ValueError('Quantity must be positive and price cannot be negative.')

                    product = Product.objects.select_for_update().get(id=product_id)

                    PurchaseItem.objects.create(
                        purchase=purchase,
                        product=product,
                        quantity=quantity,
                        purchase_price=price
                    )

                    product.current_stock += quantity
                    product.save()

                    total_amount += quantity * price

                purchase.total_amount = total_amount
                purchase.save()

            messages.success(request, 'Purchase recorded successfully!')

        except (Supplier.DoesNotExist, Product.DoesNotExist, ValueError):
            messages.error(request, 'Invalid purchase information. Please check your entries.')

        return redirect('purchase_list')

    purchases = Purchase.objects.all().order_by('-id')
    suppliers = Supplier.objects.all()
    products = Product.objects.all()

    return render(request, 'sales/purchase_list.html', {
        'purchases': purchases,
        'suppliers': suppliers,
        'products': products
    })
def purchase_sales(request):
    return render(request, 'sales/purchase_sales.html')
def sale_list(request):

    if request.method == 'POST':
        product_ids = request.POST.getlist('product')
        quantities = request.POST.getlist('quantity')

        if not product_ids:
            messages.error(request, 'Please select at least one product.')
            return redirect('sale_list')

        try:
            with transaction.atomic():

                sale = Sale.objects.create(total_amount=0)
                total_amount = Decimal('0.00')

                for product_id, quantity in zip(product_ids, quantities):

                    quantity = int(quantity)

                    if quantity <= 0:
                        raise ValueError('Quantity must be greater than zero.')

                    product = Product.objects.select_for_update().get(
                        id=product_id
                    )

                    if product.current_stock < quantity:
                        raise ValueError(
                            f'Insufficient stock for {product.name}. '
                            f'Available stock: {product.current_stock}.'
                        )

                    sale_price = product.price

                    SaleItem.objects.create(
                        sale=sale,
                        product=product,
                        quantity=quantity,
                        sale_price=sale_price
                    )

                    product.current_stock -= quantity
                    product.save()

                    total_amount += sale_price * quantity

                sale.total_amount = total_amount
                sale.save()

            messages.success(request, 'Sale recorded successfully!')

        except (Product.DoesNotExist, ValueError, InvalidOperation):
            messages.error(
                request,
                'Unable to record sale. Please check the product and quantity.'
            )

        return redirect('sale_list')

    sales = Sale.objects.all().order_by('-id')
    products = Product.objects.all()

    return render(request, 'sales/sales_list.html', {
        'sales': sales,
        'products': products
    })
def sale_detail(request, sale_id):

    sale = get_object_or_404(Sale, id=sale_id)

    sale_items = []

    for item in sale.items.select_related('product'):
        subtotal = item.sale_price * item.quantity

        sale_items.append({
            'item': item,
            'subtotal': subtotal
        })

    return render(request, 'sales/sale_detail.html', {
        'sale': sale,
        'sale_items': sale_items
    })
def purchase_detail(request, purchase_id):
    purchase = get_object_or_404(Purchase, id=purchase_id)

    purchase_items = []

    for item in purchase.items.select_related('product'):
        subtotal = item.purchase_price * item.quantity

        purchase_items.append({
            'item': item,
            'subtotal': subtotal
        })

    return render(request, 'sales/purchase_detail.html', {
        'purchase': purchase,
        'purchase_items': purchase_items
    })