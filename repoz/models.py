from django.db import models 
from django.contrib.auth.models import User

from django.db.models.signals import pre_delete
from django.dispatch import receiver

# Create your models here.
class File_Repoz(models.Model):
    file_storage = models.TextField(max_length=50 , blank = True)
    date_create = models.DateTimeField(auto_now_add=True , blank=True)
    date_update = models.DateTimeField(auto_now=True, blank=True)
    opisanie = models.TextField(max_length=200, blank=True)
    user = models.ForeignKey(User , on_delete=models.CASCADE , blank= True , null=True)
    
    
class Soderzhanie(models.Model):
    files = models.FileField(upload_to='uploads/' , blank= True)
    file_key = models.ForeignKey(File_Repoz, on_delete=models.CASCADE, blank=True)
    
@receiver(pre_delete, sender=Soderzhanie)
def delete_file_on_s3(sender, instance, **kwargs):
    if instance.files:
        instance.files.delete(save=False)