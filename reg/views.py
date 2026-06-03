from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reg:login')
    else:
        form = UserCreationForm()
    return render(request , 'register/register.html' , {'form':form})


def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username= username , password = password)
        if user is not None:
            login(request , user)
            return redirect('repoz/index')
    return render(request , 'reg/login.html')



def logout_view(request):
    logout(request)
    return redirect('reg:login')
