from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from django.contrib.auth.models import Group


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
