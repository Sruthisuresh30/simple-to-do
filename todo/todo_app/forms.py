from django import forms
from .models import Todo  # assuming your model is called Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['task']  # update these field names if your model differs
