from django.db import models
from django.contrib.auth.models import AbstractUser



class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)
    is_online = models.BooleanField(default=False, blank=False)
    is_google_user = models.BooleanField(default=False)

class Profile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='pic_1.jpg', upload_to='profile', blank=True)
    bio = models.TextField(default='Always be nice to those who has access to your toothbrush',blank=True)


    def __str__(self):
        return self.user.username

