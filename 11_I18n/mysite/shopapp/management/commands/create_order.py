from django.core.management import BaseCommand
from django.contrib.auth.models import User

from shopapp.models import Order


class Command(BaseCommand):
    """
    Creates order
    """
    def handle(self, *args, **options):
        self.stdout.write("Create order")

        user = User.objects.get(username="admin")
        order = Order.objects.get_or_create(
            purchase_city='Baku',
            promo_code='CityBaku',
            user=user,
        )
        self.stdout.write(f"Created order {order}")
