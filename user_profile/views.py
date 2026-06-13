from django.shortcuts import render, redirect, get_object_or_404
from django.db.models.signals import post_save
from django.dispatch import receiver

from users.models import User, Profile
from orders.models import Order
from .forms import ProfileUpdateForm, UserUpdateForm




def update_profile(request):

    if request.method == 'POST':

        user = request.user
        bio = request.POST.get('bio')
        image = request.POST.get('image')

        print(user,bio)

        if user:
            profile = Profile.objects.create(
                user = user,
                bio = bio,
                image = image
            )

            profile.save()
            return redirect('user_profile:profile')
            


        user_form = UserUpdateForm(request.POST)
        profile_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
           
        )

        if user_form and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('user_profile:profile')
    
    else:

        user_form = UserUpdateForm()
        profile_form = ProfileUpdateForm()
        return render(request, 'user_profile/update_profile.html', {'user_form':user_form, 'profile_form':profile_form})


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    
    if created:
        Profile.objects.create(user=instance)

def profile(request):

    if request.user.is_authenticated:
        user = request.user.username
        user = User.objects.get(username=user)
        profiles = user.profile.all()
        orders = user.order_set.all()
        total = orders.count()

        for profile in profiles:

            profile = profile
        

    return render(request, 'user_profile/index.html', {'user':user,'profile':profile, 'total':total})

def user_orders(request):

    user = request.user
    orders = user.order_set.all()
    

    return render(request, 'user_profile/orders.html', {'orders':orders})

def order(request, pk):

    order = get_object_or_404(Order, pk=pk)
    orders = order.items.all()

    return render(request, 'user_profile/order.html', {'orders':orders})





            