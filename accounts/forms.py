from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15, required=False, label="Số điện thoại")

    class Meta:
        model = User
        fields = ["username", "email", "phone", "password1", "password2"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email", "phone", "default_address"]
        labels = {
            "first_name": "Họ",
            "last_name": "Tên",
            "email": "Email",
            "phone": "Số điện thoại",
            "default_address": "Địa chỉ mặc định",
        }
