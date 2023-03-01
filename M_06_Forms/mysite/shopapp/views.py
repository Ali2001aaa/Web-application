from django.http import HttpResponse, HttpRequest
from django.shortcuts import render, redirect, reverse
from django.contrib.auth.models import Group
from .models import Cars, Order
from .forms import CarsForm, OrderForm


def shop_index(request: HttpRequest):
    products = [
        ('Laptop', 780),
        ('Desktop', 1480),
        ('Smartphone', 1280),
    ]
    car_list = ['Cars', [
        'Mercedes', ['C-class', 'E-class', 'S-class'],
        'Mitsubishi', ['L-200', 'Lancer']
    ]
               ]
    context = {
        'products': products,
        'cars': car_list,
    }
    return render(request, 'shopapp/shop-index.html', context=context)


def groups_list(request: HttpRequest):
    context = {
        'groups': Group.objects.prefetch_related('permissions').all(),
    }
    return render(request, 'shopapp/groups_list.html', context=context)


def cars_list(request: HttpRequest):
    context = {
        'cars': Cars.objects.all(),
    }
    return render(request, 'shopapp/cars_list.html', context=context)


def create_car(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = CarsForm(request.POST)
        if form.is_valid():
            form.save()
            url = reverse('shopapp:cars_list')
            return redirect(url)
    else:
        form = CarsForm()
    context = {
        "form": form,
    }
    return render(request, "shopapp/create-car.html", context=context)


def orders_list(request: HttpRequest):
    context = {
        'orders': Order.objects.select_related('user').prefetch_related('cars').all(),
    }
    return render(request, 'shopapp/order_list.html', context=context)


def create_order(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            url = reverse('shopapp:orders_list')
            return redirect(url)
    else:
        form = OrderForm()
    context = {
        "form": form,
    }
    return render(request, "shopapp/create-order.html", context=context)
