from django import forms
from .models import FileStorage


class StorageForm(forms.ModelForm):
    """Форма создания нового файлового хранилища."""

    class Meta:
        model = FileStorage
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'description': forms.TextInput(attrs={'class': 'form-input'}),
        }
