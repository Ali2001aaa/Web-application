from django.db import models


class Author(models.Model):
    """Author model"""
    first_name = models.CharField(max_length=255, verbose_name='first_name')
    last_name = models.CharField(max_length=255, verbose_name='last_name')
    age = models.SmallIntegerField(verbose_name='age')

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Book(models.Model):
    """Book model"""
    name = models.CharField(max_length=255, verbose_name='name')
    isbn = models.SmallIntegerField(verbose_name='isbn')
    published = models.DateField(verbose_name='date')
    pages = models.SmallIntegerField(verbose_name='pages')
    author = models.ForeignKey('Author', related_name='books', on_delete=models.CASCADE)

    def __str__(self):
        return self.name
