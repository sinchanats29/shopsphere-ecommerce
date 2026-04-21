from django import forms
from .models import Contactmodel


class Contact(forms.ModelForm):
    class Meta:
        model=Contactmodel
        fields=['firstname','lastname','email','phone','message']

        from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
import re

class SignUpForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        label='Password',
        help_text='Password must be at least 7 characters long and include letters, numbers, and special characters.'
    )
    confirm_password = forms.CharField(widget=forms.PasswordInput, label='Confirm Password')

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean_password(self):
        password = self.cleaned_data.get('password')

        # Password length check
        if len(password) < 7:
            raise ValidationError("Password must be at least 7 characters long.")

        # Must contain at least one letter
        if not re.search(r'[A-Za-z]', password):
            raise ValidationError("Password must contain at least one letter (A-Z or a-z).")

        # Must contain at least one number
        if not re.search(r'\d', password):
            raise ValidationError("Password must contain at least one number (0-9).")

        # Must contain at least one special character
        if not re.search(r'[@$!%*?&^#_+=-]', password):
            raise ValidationError("Password must contain at least one special character (e.g. @, #, $, %).")

        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match!")

        return cleaned_data