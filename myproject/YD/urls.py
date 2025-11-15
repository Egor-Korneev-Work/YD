from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create_order/', views.create_order, name='create_order'),
    path('order_form/', views.order_form, name='order_form'),
    path('list_orders/', views.list_orders, name='list_orders'),
    path('list_clients/', views.list_clients, name='list_clients'),
    path('list_products/', views.list_products, name='list_products'),
    path('list_employees/', views.list_employees, name='list_employees'),
    path('api/stats/', views.get_stats, name='get_stats'),
]