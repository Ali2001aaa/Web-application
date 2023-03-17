from django.core.management import BaseCommand
from shopapp.models import Cars


class Command(BaseCommand):
    """
    Creates cars
    """
    def handle(self, *args, **options):
        self.stdout.write("Create cars")

        car_names = {
            "Mercedes",
            "Toyota",
            "Mitsubishi",
            "BMW",
        }
        for car_name in car_names:
            car, created = Cars.objects.get_or_create(name=car_name)
            self.stdout.write(f"Created car {car.name}")
        self.stdout.write(self.style.SUCCESS("Cars created"))
