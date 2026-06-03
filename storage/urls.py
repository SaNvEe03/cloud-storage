from django.urls import path
from . import views

app_name = 'storage'

urlpatterns = [
    path('', views.index, name='home'),
    path('create/', views.create_storage, name='create'),
    path('storage/<int:storage_id>/', views.storage_detail, name='storage_detail'),
    path('storage/<int:item_id>/delete/', views.delete_file, name='delete_file'),
]
