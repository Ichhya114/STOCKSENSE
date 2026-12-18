
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Product, Category, StockAdjustment
from django.db import transaction

def product_list(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        sku = request.POST.get('sku')
        current_stock = request.POST.get('current_stock')
        reorder_level = request.POST.get('reorder_level')
        price = request.POST.get('price')
        category_id = request.POST.get('category')

        category = Category.objects.filter(id=category_id).first() if category_id else None

        Product.objects.create(
            name=name,
            sku=sku,
            current_stock=current_stock,
            reorder_level=reorder_level,
            price=price,
            category=category
        )

        return redirect('product_list')

    products = Product.objects.all()
    categories = Category.objects.all()

    return render(request, 'product_list.html', {
        'products': products,
        'categories': categories
    })


def category_list(request):
    if request.method == 'POST':
        category_name = request.POST.get('category_name')
        description = request.POST.get('description')

        if category_name:
            Category.objects.create(
                category_name=category_name,
                description=description
            )

        return redirect('category_list')

    categories = Category.objects.all()

    return render(request, 'category_list.html', {
        'categories': categories
    })
def stock_adjustment_list(request):

    if request.method == 'POST':

        product_id = request.POST.get('product')
        adjustment_type = request.POST.get('adjustment_type')
        quantity = request.POST.get('quantity')
        reason = request.POST.get('reason')
        notes = request.POST.get('notes')

        product = Product.objects.get(id=product_id)

        previous_stock = product.current_stock

        if adjustment_type == 'INCREASE':
            new_stock = previous_stock + int(quantity)

        else:
            new_stock = previous_stock - int(quantity)

        if new_stock < 0:
            messages.error(request, "Stock cannot be negative.")
            return redirect('stock_adjustments')

        StockAdjustment.objects.create(
            product=product,
            adjustment_type=adjustment_type,
            quantity=quantity,
            reason=reason,
            notes=notes,
            previous_stock=previous_stock,
            new_stock=new_stock
        )

        product.current_stock = new_stock
        product.save()

        messages.success(request, "Stock adjustment recorded successfully!")

        return redirect('stock_adjustments')

    products = Product.objects.all().order_by('name')

    adjustments = StockAdjustment.objects.select_related(
        'product'
    ).order_by('-adjustment_date')

    return render(request, 'stock_adjustment_list.html', {
        'products': products,
        'adjustments': adjustments
    })