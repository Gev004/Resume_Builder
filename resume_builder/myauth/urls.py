from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView
from .views import *

app_name = "myauth"

urlpatterns = [
   path("login/", LoginView.as_view(template_name="myauth/login.html",redirect_authenticated_user=True), name="login"),
   path("logout/", Logout.as_view(), name="logout"),
   path('register/', register, name='register'),
]