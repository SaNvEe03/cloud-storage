from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt

from .forms import StorageForm
from .models import FileStorage, StorageItem


@login_required
def index(request):
    """Главная страница — список хранилищ текущего пользователя."""
    storages = FileStorage.objects.filter(user=request.user)
    return render(request, 'storage/index.html', {'storages': storages})


@csrf_exempt
@login_required
def create_storage(request):
    """Создание нового хранилища (папки)."""
    if request.method == 'POST':
        form = StorageForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = request.user
            instance.save()
            return redirect('storage:home')
    else:
        form = StorageForm()
    return render(request, 'storage/create_storage.html', {'form': form})


@csrf_exempt
@login_required
def storage_detail(request, storage_id):
    """Просмотр и загрузка файлов в конкретное хранилище."""
    storage = get_object_or_404(FileStorage, id=storage_id)

    if request.method == 'POST':
        # Загрузка одного или нескольких файлов за один запрос
        for uploaded_file in request.FILES.getlist('files'):
            StorageItem.objects.create(file=uploaded_file, storage=storage)
        return redirect('storage:storage_detail', storage_id=storage.id)

    return render(request, 'storage/storage_detail.html', {'storage': storage})


@csrf_exempt
@login_required
def delete_file(request, item_id):
    """Удаление файла из хранилища (сигнал pre_delete удаляет файл из S3)."""
    item = get_object_or_404(StorageItem, id=item_id)
    if request.method == 'POST':
        parent_id = item.storage.id
        item.delete()
        return redirect('storage:storage_detail', storage_id=parent_id)
    return redirect('storage:home')
