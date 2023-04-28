from rest_framework.routers import DefaultRouter
from .views import BookView, AuthorView

router = DefaultRouter()
router.register(r'books', BookView, basename='user')
router.register(r'authors', AuthorView, basename='user')
urlpatterns = router.urls
