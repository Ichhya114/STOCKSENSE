from django.shortcuts import render
from django.db.models import F
from inventory.models import Product
from django.contrib.auth.decorators import login_required


@login_required
def dashboard_view(request):
    total_products = Product.objects.count()
    low_stock_count = Product.objects.filter(current_stock__lte=F('reorder_level')).count()

    context = {
        'total_products': total_products,
        'low_stock_count': low_stock_count,
        'action_alerts': [],
    }
    return render(request, 'dashboard.html', context)