from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from accounts.models import EduUser


class NewUserForm(UserCreationForm):
    class Meta:
        model = EduUser
        fields = ['profil_pic', 'first_name', 'last_name',
                  'role', 'email', 'password1', 'password2']

        def save(self, commit=True):
            user = super().save(commit=False)
            user.username = user.email
            if commit:
                user.save()
            return user

class LoginForm(AuthenticationForm):
    username = forms.EmailField(label="Adresse e-mail",
    widget=forms.EmailInput(attrs={
            'placeholder': 'exemple@email.com'
        })
    )
    remember = forms.BooleanField(required=False, label="Se souvenir de moi", widget=forms.CheckboxInput())
