from django.forms import ModelForm
from django.contrib.auth.models import Group
from .models import Cars, Order


class GroupForm(ModelForm):
    class Meta:
        model = Group
        fields = 'name',
