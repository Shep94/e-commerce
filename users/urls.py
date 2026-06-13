from django.urls import path
from . import views
#from .views import Google_login
app_name = 'users'

urlpatterns = [
    path('', views.login_view, name='login'),
 #   path('auth/google/', Google_login.as_view(), name='google_login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('change_password/', views.password_change, name='password_change'),
    path('profile/', views.profile_view, name='profile_view'),
]