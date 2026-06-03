from django.contrib import admin
from .models import FileStorage, StorageItem

admin.site.register(FileStorage)
admin.site.register(StorageItem)
