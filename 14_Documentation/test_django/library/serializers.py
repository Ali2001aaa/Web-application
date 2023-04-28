from rest_framework import serializers
from .models import Book, Author


class BookSerializer(serializers.ModelSerializer):
    """Boom serializer"""
    class Meta:
        model = Book
        fields = ('id', 'name', 'isbn', 'published', 'pages', 'author_id')


class AuthorSerializer(serializers.ModelSerializer):
    """Author serializer"""
    class Meta:
        model = Author
        fields = ('id', 'first_name', 'last_name', 'age')
