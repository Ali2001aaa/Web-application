from django.urls import path
from .views import shop_index, groups_list, cars_list, orders_list

app_name = 'shopapp'
urlpatterns = [
    path("", shop_index, name='index'),
    path("groups/", groups_list, name='groups_list'),
    path("cars/", cars_list, name='cars_list'),
    path("orders/", orders_list, name='orders_list'),
]
