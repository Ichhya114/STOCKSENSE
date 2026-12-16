
from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('core.urls')),          # Dashboard
    path('products/', include('inventory.urls')),  # <-- A
path('', RedirectView.as_view(
        pattern_name='login',
        permanent=False
    )),
]
