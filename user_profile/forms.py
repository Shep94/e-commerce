from django import forms
from django.contrib.auth.models import User
from users.models import Profile

class UserUpdateForm(forms.Form):

    class Meta:

        user = User
        fields = ['username', 'email']


class ProfileUpdateForm(forms.Form):

    bio = forms.CharField(max_length=50)
    image = forms.ImageField()

    class Meta:

        profile = Profile
        fields = ['bio', 'image']
