from django.urls import path 
from .import views

urlpatterns=[
    path('purchase-sales/', views.purchase_sales, name='sales_dashboard'),
    path('purchase/', views.purchase_list, name='purchase_list'),
     path('sales/', views.sale_list, name='sale_list'),
     path('sales/<int:sale_id>/', views.sale_detail, name='sale_detail'),
     path('purchase/<int:purchase_id>/', views.purchase_detail, name='purchase_detail'),
]