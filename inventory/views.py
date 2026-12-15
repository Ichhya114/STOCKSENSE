from django.shortcuts import render, redirect
from .models import Product

def product_list(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        sku = request.POST.get('sku')
        current_stock = request.POST.get('current_stock')
        reorder_level = request.POST.get('reorder_level')
        price = request.POST.get('price')

        Product.objects.create(
            name=name,
            sku=sku,
            current_stock=current_stock,
            reorder_level=reorder_level,
            price=price
        )
        return redirect('/products/')

    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})