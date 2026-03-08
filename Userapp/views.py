from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from . forms import UserRegisterForm
from django.contrib.auth import get_user_model, login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
# Create your views here.

def registerview(request):
    if request.user.is_authenticated:
        return redirect("Userapp:home")
    
    if request.method == "POST":
        form  = UserRegisterForm(request.POST)
        
        if form.is_valid():
            password1 = form.cleaned_data.get('password1')
            password2 = form.cleaned_data.get('password2')
            
            if password1 != password2:
                messages.error(request, "Password doesn't match")
            else:
                user=form.save()
                #return redirect("home") #if you want thte user to again login if not
                login(request, user)
                messages.success(request, "registration successfull")
                return redirect("Userapp:home")
    else:   
        form = UserRegisterForm()
    return render(request, "user/register.html",{'form':form})


@never_cache
def loginview(request):
    if request.user.is_authenticated:
        return redirect("Userapp:home")
    
    if request.method == "POST":
        form = AuthenticationForm(request=request, data=request.POST)
        
        if form.is_valid():
            
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(
                username = username,
                password = password
            )
            if user is not None:
                login(request, user)
                messages.success(request, f"login successfully { user.username} ")
                return redirect("Userapp:home")
            else:
                messages.error(request, "invalid creaditails,  try Again")
             
        else:
            messages.error(request, "enter valid data")             
    else:               
        form = AuthenticationForm()
    return render(request, "user/login.html",{'form':form})

            
@login_required
@never_cache
def logoutview(request):
    logout(request)
    messages.info(request, "logout successfully")
    return redirect("Userapp:login")

@login_required
@never_cache
def homeview(request):
    return render(request, "user/home.html", {})
            

