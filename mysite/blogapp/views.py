from django.shortcuts import render

from django.views.generic import ListView, CreateView
from .models import Article


class ArticlesListView(ListView):
    queryset = (
        Article.objects
        .defer("content")
        .select_related('author')
        .prefetch_related('articles')
    )

