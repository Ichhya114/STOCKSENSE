
from django.shortcuts import render, redirect
from .models import Product, Category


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
