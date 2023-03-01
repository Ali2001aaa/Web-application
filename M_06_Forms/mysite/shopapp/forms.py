from django import forms
from .models import Cars, Order


class CarsForm(forms.ModelForm):
    class Meta:
        model = Cars
        fields = 'name', 'price', 'description', 'discount'


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = 'purchase_city', 'promo_code', 'cars', 'user'
