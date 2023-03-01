from django.urls import path
from .views import shop_index, groups_list, cars_list, orders_list, create_car, create_order

app_name = 'shopapp'
urlpatterns = [
    path("", shop_index, name='index'),
    path("groups/", groups_list, name='groups_list'),
    path("cars/", cars_list, name='cars_list'),
    path("cars/create/", create_car, name='create_car'),
    path("orders/", orders_list, name='orders_list'),
    path("orders/create/", create_order, name='create_order')
]
