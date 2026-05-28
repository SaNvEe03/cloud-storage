

from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from .forms import Add_new_storage
from .models import  File_Repoz , Soderzhanie
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from storages.backends.s3boto3 import S3Boto3Storage


@login_required
def index(request):
    doc = File_Repoz.objects.filter(user = request.user)
    return render(request , 'repoz/index.html', {'doc':doc})

@login_required
def create_storage(request):
    
    if request.method == 'POST':
        f = Add_new_storage(request.POST)
        if f.is_valid():
            instance = f.save(commit=False)
            instance.user = request.user 
            instance.save() 
            return redirect('/')
    else:
        f = Add_new_storage()
        return render(request , 'repoz/create_file.html', {'form': f, }  )


@login_required   
def storage(request , file_storage):
    storage = get_object_or_404(File_Repoz , id =file_storage )
    
    if request.method == 'POST':
        files = request.FILES.getlist('files')
        for f in files:
            Soderzhanie.objects.create(
                files=f,
                file_key=storage,
            )
        return redirect('repoz:storage', file_storage=storage.id)
    
    context = {'file': storage}
    return render(request, 'repoz/hran.html', context)

    
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request , 'repoz/register.html' , {'form':form})


def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username= username , password = password)
        if user is not None:
            login(request , user)
            return redirect('home')
    return render(request , 'register/login')



# def logout_view(request):
#     logout(request)
#     return redirect('register/login')
