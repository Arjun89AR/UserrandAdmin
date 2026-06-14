from django.urls import path
from . views import  adminlogin, createuser, adminhome, deleteuser, edituser, userdetail, searchuser, adminlogout


app_name = "admin_app"

urlpatterns = [
    path("adminlogin/", adminlogin, name="adminlogin"),
    path("adminhome/", adminhome, name="adminhome"), 
    path("createuser/", createuser.as_view(), name="createuser"),
    path("<int:pk>/deleteuser", deleteuser.as_view(), name="deleteuser"),
    path("edituser/<int:pk>/", edituser.as_view(), name="edituser"),
    path("userdetail/<int:pk>/", userdetail.as_view(), name="userdetail"),
    path("searchuser/", searchuser, name="searchuser"),
    path("adminlogout/", adminlogout, name="adminlogout"),
    
        
]