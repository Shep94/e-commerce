from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Profile

User = get_user_model()
print('were here')
@receiver(post_save, sender=User)
def create_profile(sender,instance, created, **kwargs):
    try:
        print('activated')
        if created:
            print('************')
            print('working')
            profile, made= Profile.objects.get_or_create(user=instance)
            print(profile,made)
    except Exception as e:
        print(e)