from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import pre_delete
from django.dispatch import receiver


class FileStorage(models.Model):
    """Логическое хранилище (папка) пользователя."""

    name = models.TextField(max_length=50, blank=True)
    description = models.TextField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)


class StorageItem(models.Model):
    """Файл, прикреплённый к хранилищу."""

    # Файл загружается в S3-бакет по пути uploads/
    file = models.FileField(upload_to='uploads/', blank=True)
    storage = models.ForeignKey(FileStorage, on_delete=models.CASCADE, blank=True)


@receiver(pre_delete, sender=StorageItem)
def delete_file_from_s3(sender, instance, **kwargs):
    """Удаляет физический файл из S3 при удалении записи StorageItem."""
    if instance.file:
        instance.file.delete(save=False)
