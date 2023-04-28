from rest_framework import viewsets
from rest_framework.mixins import RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin
from .models import Book, Author
from .serializers import BookSerializer, AuthorSerializer
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend


class StandardResultsSetPagination(PageNumberPagination):
    """
    Pagination class
    """
    page_size = 3
    page_size_query_param = 'page_size'
    max_page_size = 1000


class BookView(viewsets.ModelViewSet):
    """View class to get list of books and edit them"""
    queryset = Book.objects.all()
    pagination_class = StandardResultsSetPagination
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = {
            'name': ['exact'],
            'author_id': ['exact'],
            'pages': ['gt', 'lt', 'exact']
    }


class AuthorView(viewsets.ModelViewSet):
    """View class to get list of authors"""
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['first_name', 'last_name', 'age']
