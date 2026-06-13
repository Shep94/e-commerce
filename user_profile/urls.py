from django.urls import path

from . import views

app_name = 'user_profile'

urlpatterns = [
    path('', views.profile, name='profile'),
  #  path('create_profile/', views.create_profile, name='create_profile'),
    path('update_profile/', views.update_profile, name='update_profile'),
    path('user_orders/', views.user_orders, name='user_orders'),
    path('user_order/<int:pk>/', views.order, name='order')
]