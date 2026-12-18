from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_not_required
from django.http.response import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from users.forms import LoginForm


@login_not_required
def login_user(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(
                request, username=cd["username"], password=cd["password"]
            )
            if user and user.is_active:
                login(request, user)
                return HttpResponseRedirect("/")
    else:
        form = LoginForm()
    form = LoginForm()
    return render(request, "users/login.html", {"form": form})


def logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse("users:login"))
