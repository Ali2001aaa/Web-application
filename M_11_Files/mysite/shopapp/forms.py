from django import forms
from django.contrib.auth.models import Group
from .models import Cars


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = 'name',


class CarsForm(forms.ModelForm):
    class Meta:
        model = Cars
        fields = 'name', 'price', 'description', 'discount', 'preview',

    images = forms.ImageField(
        widget=forms.ClearableFileInput(attrs={'multiple': True}),
    )
