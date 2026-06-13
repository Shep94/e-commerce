from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.utils.timezone import now
#from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
#from dj_rest_auth.registration.views import SocialLoginView

from .models import Profile

def profile_view(request):

    profile = request.user.profile
    orders = request.user.order_set.all().count()

    return render(request, 'user_profile/index.html', {'profile':profile, 'orders':orders})


User = get_user_model()

#class Google_login(SocialLoginView):
 #   adapter_class = GoogleOAuth2Adapter

  #  def get_response(self):
   #     response = super().get_response()
    #    user = self.user
     #   user.is_google_user = True
      #  user.save()
       # return response

def register(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if len(password1 ) < 6:
            messages.error(request, 'Password too short')
            return redirect('users:register')


        if not username:
            messages.error(request,'Username must be set')
            return redirect('users:register')

        if password1 != password2:
            messages.error(request,'Password do not match')
            return redirect('users:register')

        if User.objects.filter(username=username).exists():
            messages.error(request,'Username already taken')
            return redirect('users:register')

        if User.objects.filter(email=email).exists():
            messages.error(request,'Email already exists')
            return redirect('users:register')

        user = User.objects.create_user(
            username = username,
            email = email,
            password = password1
        )
        
        
        
       
        messages.success(request,'Account created successfully')
        return redirect('users:login')

    return render(request, 'users/register2.html')


def login_view(request):
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username:
            messages.error(request,'Username must not be empty')
            return render(request,'users/login.html')

        if password is None:
            messages.error(request, 'Enter password')
            return render(request, 'users/login.html')
            
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            user.is_online = True
            user.save()
            
           
            return redirect('products:index')
        else:
            messages.error(request,'invalid username or password')
            return render(request,'users/login.html')
    return render(request, 'users/login2.html')

def logout_view(request):

    if request.user.is_authenticated:

        request.user.is_online = False
        request.user.last_login = now()
        request.user.save()


    logout(request)
    

    
    return redirect('users:login')

def password_change(request):

    if request.method == 'POST':

        if request.user.is_authenticated:

            old_password = request.POST.get('password1')
            new_password = request.POST.get('password2')

            if request.user.password == old_password:

                request.user.password = new_password
                request.user.save()

                messages.success(request, 'Password Changed!!')
                return redirect('users:login')
            
            else:
                messages.error(request, f"Enter corect password")
                return redirect('users:password_change')
            

        else:
            messages.error(request,'You must login first')
            return redirect('users:password_change')
        

    return render(request, 'users/password_change.html')


