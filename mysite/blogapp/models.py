from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    """
    Модель Author представляет автора статьи.
    """
    name = models.CharField(max_length=100)
    bio = models.TextField(null=False, blank=True)


class Category(models.Model):
    """
    Модель Category представляет категорию статьи.
    """
    name = models.CharField(max_length=40)


class Tag(models.Model):
    """
    Модель Tag представляет тэг, который можно назначить статье.
    """
    name = models.CharField(max_length=20)


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    pub_date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, related_name='articles')
