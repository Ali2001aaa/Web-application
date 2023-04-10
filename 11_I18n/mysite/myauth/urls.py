from django.urls import path
from .views import (
    set_session_view,
    get_session_view,
    get_cookie_view,
    set_cookie_view,
    AboutMeView,
    MyLogOutView,
    UserUpdateView,
    UserInfoView,
    RegisterView,
    FooBarView,
    UserListView,
)
from django.contrib.auth.views import LoginView

app_name = 'myauth'
urlpatterns = [
    path("login/",
         LoginView.as_view(
             template_name='myauth/login.html',
             redirect_authenticated_user=True,
         ),
         name='login'),
    path('about-me', AboutMeView.as_view(), name='about-me'),
    path('users/', UserListView.as_view(), name='user-list'),
    path('logout/', MyLogOutView.as_view(), name='logout'),
    path('users/<int:pk>', UserInfoView.as_view(), name='user-info'),
    path('users/<int:pk>/update', UserUpdateView.as_view(), name='profile_info_update'),
    path('registration/', RegisterView.as_view(), name='registration'),

    path('cookie/get/', get_cookie_view, name='cookie_get'),
    path('cookie/set/', set_cookie_view, name='cookie_set'),
    path('session/get/', get_session_view, name='session_get'),
    path('session/set/', set_session_view, name='session_set'),
    path('foo-bar/', FooBarView.as_view(), name='foo-bar'),
]
