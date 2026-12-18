
from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView
from inventory import views as inventory_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('core.urls')),  # Dashboard
    path('products/', include('inventory.urls')),
    path('categories/', inventory_views.category_list, name='category_list'),
     path('suppliers/', include('suppliers.urls')),
        path('', include('sales.urls')),
      path('adjustments/', inventory_views.stock_adjustment_list, name='stock_adjustments'), 
    path('', RedirectView.as_view(
        pattern_name='login',
        permanent=False
    )),
   
]
