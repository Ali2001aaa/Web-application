from django.contrib.auth.models import User
from django.db import models
from django.utils.translation import gettext_lazy as _


def car_preview_directory_path(instance: 'Cars', filename: str) -> str:
    return "cars/car_{pk}/preview/{filename}".format(
        pk=instance.pk,
        filename=filename
    )


class Cars(models.Model):
    class Meta:
        ordering = ['price']
        verbose_name_plural = _('cars')
        verbose_name = _('car')

    name = models.CharField(max_length=30, verbose_name=_('name'))
    description = models.TextField(null=False, blank=True, verbose_name=_('description'))
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2, verbose_name=_('price'))
    discount = models.SmallIntegerField(default=0, verbose_name=_('discount'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('created_at'))
    archived = models.BooleanField(default=False, verbose_name=_('archived'))
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name=_('created_by'))
    preview = models.ImageField(null=True, blank=True, upload_to=car_preview_directory_path, verbose_name=_('preview'))

    def __str__(self) -> str:
        return f'Cars(pk={self.pk}, name={self.name!r})'


def car_images_directory_path(instance: 'CarsImage', filename: str) -> str:
    return "cars/car_{pk}/images/{filename}".format(
        pk=instance.car.pk,
        filename=filename,
    )


class CarsImage(models.Model):
    car = models.ForeignKey(Cars, on_delete=models.CASCADE, related_name='images', verbose_name=_('car'))
    image = models.ImageField(upload_to=car_images_directory_path, verbose_name=_('image'))
    description = models.CharField(max_length=200, null=False, blank=True, verbose_name=_('description'))


class Order(models.Model):
    class Meta:
        verbose_name_plural = _('orders')
        verbose_name = _('order')
    purchase_city = models.CharField(max_length=50, null=False, blank=True, verbose_name=_('purchase_city'))
    promo_code = models.CharField(max_length=20, null=False, blank=True, verbose_name=_('promo_code'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('created_at'))
    user = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name=_('user'))
    cars = models.ManyToManyField(Cars, related_name="orders", verbose_name=_('cars'))
    receipts = models.FileField(null=True, upload_to='orders/receipts', verbose_name=_('receipts'))
