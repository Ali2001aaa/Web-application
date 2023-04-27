from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import BookView, AuthorView

router = DefaultRouter()
router.register(r'books', BookView, basename='user')
router.register(r'authors', AuthorView, basename='user')
urlpatterns = router.urls
# app_name = "library"
#
# urlpatterns = [
#     path('books/', BookView.as_view({'get': 'list'})),
#     path('books/<int:pk>', BookView.as_view({'get': 'retrieve'})),
# ]
