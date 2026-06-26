from django.shortcuts import render, redirect
from django.views import View

from django.contrib.auth import authenticate, login
from .models import User


# Create your views here.
class LoginView(View):
    login_template = 'login.html'


    def get(self,request):
        return render(request, self.login_template)

    def post(self, request):

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect("home_screen")

        return render(
            request,
            self.login_template,
            {
                "error_message": "Invalid username or password."
            }
        )