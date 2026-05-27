from django import forms
from .models import File_Repoz , Soderzhanie , User
class Add_new_storage(forms.ModelForm):
    class Meta:
        model = File_Repoz
        fields = ['file_storage', 'opisanie']
        widgets = {'opisanie':forms.TextInput(attrs={'class': 'form-input'}),
                   'file_storage':forms.TextInput(attrs={'class': 'form-input'})
                   }


