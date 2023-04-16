from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _


def user_avatar_directory_path(instance: 'User', filename: str) -> str:
    return "myauth/user_{pk}/avatar/{filename}".format(
        pk=instance.pk,
        filename=filename
    )


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name=_('user'))
    bio = models.TextField(max_length=500, blank=True, verbose_name=_('bio'))
    agreement_accepted = models.BooleanField(default=False, verbose_name=_('agreement_accepted'))
    avatar = models.ImageField(null=True, blank=True, upload_to=user_avatar_directory_path, verbose_name=_('avatar'))
