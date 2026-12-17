from django import forms
from django.forms.widgets import TextInput, PasswordInput


class LoginForm(forms.Form):
    username = forms.CharField(
        label="Логин", widget=TextInput(attrs={"class": "form-input"}), max_length=100
    )
    password = forms.CharField(
        label="Пароль",
        widget=PasswordInput(attrs={"class": "form-input"}),
        max_length=100,
    )
