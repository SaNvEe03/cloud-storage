from django.shortcuts import get_object_or_404, redirect, render
from .forms import Add_new_storage
from .models import  File_Repoz , Soderzhanie
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import cache_page
from django.views.decorators.csrf import csrf_exempt



@login_required
def index(request):
    doc = File_Repoz.objects.filter(user = request.user)
    return render(request , 'repoz/index.html', {'doc':doc})



@csrf_exempt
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



@csrf_exempt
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


@csrf_exempt
@login_required
def delete_files(request, obj_id):
    obj = Soderzhanie.objects.get(id = obj_id)
    if request.method == 'POST':
        parent_id = obj.file_key.id
        obj.delete()
        return redirect('repoz:storage', file_storage = parent_id)
    return redirect('home')
    

    
    
