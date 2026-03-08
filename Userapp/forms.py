from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User
from . models import UserData

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(max_length=200, required="True")
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', "username", 'email', 'password1', 'password2']
  
        
        
        
        def save(self, commit=True):
            user = super(self, UserCreationForm).save(commit=False)
            user.email = self.cleaned_data['email']
            if commit:
                user.save()
                UserData.objects.create(user=user)
            return user
            
