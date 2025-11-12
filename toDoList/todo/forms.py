from django import forms 
from .models import List


class CreateList(forms.ModelForm):
  class Meta:
    model = List
    fields = ['name']