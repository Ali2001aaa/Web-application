from django.core.management import BaseCommand

from shopapp.models import Order, Cars


class Command(BaseCommand):
    def handle(self, *args, **options):
        order = Order.objects.first()
        if not order:
            self.stdout.write('No order found')
            return

        cars = Cars.objects.all()

        for car in cars:
            order.cars.add(car)

        order.save()

        self.stdout.write(f'Cars succesfully added {order.cars.all()} to order {order}')
