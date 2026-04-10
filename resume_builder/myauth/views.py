from django.shortcuts import render,redirect
from .forms import CustomUserCreationForm
from django.views import View
from django.contrib.auth import logout,login

# Create your views here.

class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('resume:home')
     
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            login(request,user)
            
            return redirect('resume:home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'myauth/register.html', {'form': form})