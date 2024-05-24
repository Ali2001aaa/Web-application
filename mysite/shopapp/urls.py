from django.contrib.auth.views import LoginView
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    ShopIndexView,
    ProductDetailsView,
    OrdersListView,
    ProductCreateView,
    ProductsListView,
    OrderDetailView,
    ProductUpdateView,
    ProductDeleteView,
    get_cookie_view,
    set_cookie_view,
    set_session_view,
    get_session_view,
    ShopLogoutView,
    AboutMeView,
    RegisterView,
    FooBarView,
    ProductsDataExportView,
    HelloView,
    ProductViewSet,
)

app_name = 'shopapp'

routers = DefaultRouter()
routers.register('products', ProductViewSet)

urlpatterns = [
    path("", ShopIndexView.as_view(), name='index'),
    path('api/', include(routers.urls)),
    path("products", ProductsListView.as_view(), name='products_list'),
    path("products/create", ProductCreateView.as_view(), name='product_create'),
    path("products/export", ProductsDataExportView.as_view(), name='products-export'),
    path("products/<int:pk>/", ProductDetailsView.as_view(), name='product_details'),
    path("products/<int:pk>/update", ProductUpdateView.as_view(), name='product_update'),
    path("products/<int:pk>/archive", ProductDeleteView.as_view(), name='product_delete'),
    path("orders", OrdersListView.as_view(), name='orders_list'),
    path("orders/<int:pk>", OrderDetailView.as_view(), name='order_details'),
    path(
        "login/",
        LoginView.as_view(
            template_name='shopapp/login.html',
            redirect_authenticated_user=True,
        ),
        name='login'
    ),
    path("logout/", ShopLogoutView.as_view(), name='logout'),
    path("about-me", AboutMeView.as_view(), name='about-me'),
    path("register", RegisterView.as_view(), name='register'),
]

# path("cookie/get", get_cookie_view, name='cookie-get'),
# path("cookie/set", set_cookie_view, name='cookie-set'),
# path("session/get", get_session_view, name='session-get'),
# path("session/set", set_session_view, name='session-set'),
# path("session/set", set_session_view, name='session-set'),
# path("foo-bar", FooBarView.as_view(), name='foo-bar'),
# path("hello/", HelloView.as_view(), name='hello'),
