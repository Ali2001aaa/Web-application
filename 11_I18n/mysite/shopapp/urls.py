from django.urls import path, include
from django.conf.urls import i18n
from django.conf.urls.i18n import i18n_patterns
from .views import (
    ShopIndexView,
    GroupsListView,
    CarsDetailsView,
    CarsListView,
    OrdersListView,
    OrderDetailView,
    CarsCreateView,
    CarsUpdateView,
    CarsDeleteView,
    OrdersCreateView,
    OrdersUpdateView,
    OrdersDeleteView,
    CarsDataExportView,
)

app_name = 'shopapp'
urlpatterns = [
    path("", ShopIndexView.as_view(), name='index'),
    path('i18n', include('django.conf.urls.i18n')),
    path("groups/", GroupsListView.as_view(), name='groups_list'),
    path("cars/", CarsListView.as_view(), name='cars_list'),
    path("cars/export/", CarsDataExportView.as_view(), name='cars_export'),
    path("cars/create/", CarsCreateView.as_view(), name='create_car'),
    path("cars/<int:pk>", CarsDetailsView.as_view(), name='car_details'),
    path("cars/<int:pk>/update", CarsUpdateView.as_view(), name='car_details_update'),
    path("cars/<int:pk>/archive", CarsDeleteView.as_view(), name='car_delete'),
    path("orders/", OrdersListView.as_view(), name='orders_list'),
    path("orders/create/", OrdersCreateView.as_view(), name='create_order'),
    path("orders/<int:pk>", OrderDetailView.as_view(), name='order_details'),
    path("orders/<int:pk>/update/", OrdersUpdateView.as_view(), name='order_update'),
    path("orders/<int:pk>/delete/", OrdersDeleteView.as_view(), name='order_delete'),
]
