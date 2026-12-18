from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
   path('adjustments/', views.stock_adjustment_list,
name='stock_adjustments'
),

]