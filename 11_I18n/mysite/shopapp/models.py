from django.contrib.auth.models import User
from django.db import models


def car_preview_directory_path(instance: 'Cars', filename: str) -> str:
    return "cars/car_{pk}/preview/{filename}".format(
        pk=instance.pk,
        filename=filename
    )


class Cars(models.Model):
    class Meta:
        ordering = ['price']

    name = models.CharField(max_length=30)
    description = models.TextField(null=False, blank=True)
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    discount = models.SmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    archived = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT)
    preview = models.ImageField(null=True, blank=True, upload_to=car_preview_directory_path)

    def __str__(self) -> str:
        return f'Cars(pk={self.pk}, name={self.name!r})'


def car_images_directory_path(instance: 'CarsImage', filename: str) -> str:
    return "cars/car_{pk}/images/{filename}".format(
        pk=instance.car.pk,
        filename=filename,
    )


class CarsImage(models.Model):
    car = models.ForeignKey(Cars, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to=car_images_directory_path)
    description = models.CharField(max_length=200, null=False, blank=True)


class Order(models.Model):
    purchase_city = models.CharField(max_length=50, null=False, blank=True)
    promo_code = models.CharField(max_length=20, null=False, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    cars = models.ManyToManyField(Cars, related_name="orders")
    receipts = models.FileField(null=True, upload_to='orders/receipts')
