from django.http import HttpResponse, HttpRequest
from django.shortcuts import render

from timeit import default_timer

from .models import Product, Order


def shop_index(request: HttpRequest):
    products = [
        {'Laptop': 999},
        {'Desktop': 2999},
        {'Smartphone': 1999},
    ]
    context = {
        "time_running": default_timer(),
        "products": products,
    }
    return render(request, 'shopapp/shop-index.html', context=context)


def products_list(request: HttpRequest):
    context = {
        'products': Product.objects.all(),
    }
    return render(request, 'shopapp/products_list.html', context=context)


def orders_list(request: HttpRequest):
    context = {
        'orders': Order.objects.select_related('user').prefetch_related('products').all(),
    }
    return render(request, 'shopapp/orders_list.html', context=context)
