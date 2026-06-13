from django.urls import path

from . import views


app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('orders/', views.orders, name='orders'),
    path('products/', views.products, name='products'),
    path('users/', views.users, name='users'),
    path('order/<int:pk>/', views.order, name='order'),
    path('invoice/<int:pk>/', views.generate_invoice, name='generate_invoice')
]

