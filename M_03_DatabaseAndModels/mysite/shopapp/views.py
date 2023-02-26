from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from django.contrib.auth.models import Group
from .models import Cars, Order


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


def orders_list(request: HttpRequest):
    context = {
        'orders': Order.objects.select_related('user').prefetch_related('cars').all(),
    }
    return render(request, 'shopapp/order_list.html', context=context)
