from django.urls import path
from .views import login_view
from django.contrib.auth.views import LoginView

app_name = 'myauth'
urlpatterns = [
    path("login/",
         LoginView.as_view(
             template_name='myauth/login.html',
             redirect_authenticated_user=True,
         ),
         name='login'),
]
