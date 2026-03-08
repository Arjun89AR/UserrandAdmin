from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.views.generic import DetailView
#from  .models import CreateUser
from django.contrib.auth.models import User
from Userapp.forms import UserRegisterForm
from django.urls import reverse_lazy
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.utils.decorators import method_decorator
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
#from django.contrib.auth.mod import UserCreationForm

# Create your views here.

@never_cache
def adminlogin(request):
    if request.user.is_authenticated:
        return redirect("admin_app:adminhome")
    
    if request.method == "POST":
        form = AuthenticationForm(request=request, data= request.POST)
        
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            user = authenticate(
                username = username, 
                password = password
            )
            if user is not None and user.is_superuser:
                login(request, user)
                return redirect('admin_app:adminhome')
            else:
                messages.error(request, "invalid data")
        else:
            messages.error(request, "Try again")
    else:
        form = AuthenticationForm()
    return render(request, "admin/adminlogin.html", {'form':form})  

@login_required
@never_cache
def adminlogout(request):
    logout(request)
    messages.info(request, "Loggout out Successfully")
    return redirect("admin_app:adminlogin")


@method_decorator(never_cache, name='dispatch')
class createuser(LoginRequiredMixin, CreateView):
    model = User
    form_class= UserRegisterForm
    template_name="admin/createuser.html"
    success_url = reverse_lazy("admin_app:adminhome")

@method_decorator(never_cache, name='dispatch')
class userdetail(LoginRequiredMixin, DetailView):
    model = User
    template_name = "admin/userdetail.html"

@method_decorator(never_cache, name='dispatch')
class deleteuser(LoginRequiredMixin, DeleteView):
    model = User
    template_name="admin/deleteuser.html"    
    success_url = reverse_lazy("admin_app:adminhome")
    
@method_decorator(never_cache, name='dispatch')
class edituser(LoginRequiredMixin, UpdateView):
    model = User
    fields=['first_name', 'last_name', 'username', 'email']
    template_name = "admin/edituser.html"
    success_url = reverse_lazy('admin_app:adminhome')

@login_required
@never_cache
def adminhome(request):
    if not request.user.is_superuser:
        return redirect("admin/adminlogin.html")
    
    users = User.objects.filter(is_superuser=False)
    return render(request, "admin/adminhome.html", {'object_list':users})
    

@login_required
@never_cache
def searchuser(request):
    if request.method == 'POST':
        search = request.POST.get('search')
        if search:
            searched = User.objects.filter(username__icontains = search)
        else:
            searched= None
        return render(request, "admin/search_user.html", {'search':search, 'searched':searched})
    else:        
        return render(request, "admin/search_user.html", {})