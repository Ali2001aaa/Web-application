from django.db import models


class Cars(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField(null=False, blank=True)