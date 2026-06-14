from django.urls import path
from . views import registerview, loginview, logoutview, homeview, landing
app_name="Userapp"

urlpatterns=[
    path("", landing, name=""),
    path("register/", registerview, name ="register"),
    path("login/", loginview, name="login"),
    path("logout/", logoutview, name ="logout"), 
    path("home/", homeview, name = "home"),

]