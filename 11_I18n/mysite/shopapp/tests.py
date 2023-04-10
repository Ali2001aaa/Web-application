from django.contrib.auth.models import User, Permission
from django.test import TestCase
from django.urls import reverse

from string import ascii_letters
from random import choices

from shopapp.models import Cars, Order
from django.conf import settings


class CarsCreateViewTestCase(TestCase):
    def setUp(self) -> None:
        self.car_name = "".join(choices(ascii_letters, k=10))
        Cars.objects.filter(name=self.car_name).delete()

    def test_create_car(self):
        response = self.client.post(
            reverse('shopapp:create_car'),
            {
                'name': self.car_name,
                'price': '45000',
                'description': 'Car',
                'discount': '2',
                'created_by': 1
            }
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn(str(settings.LOGIN_URL), response.url)


class CarDetailsViewTestCase(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.user = User.objects.create_user("username")
        cls.car = Cars.objects.create(name='Best car', created_by_id=cls.user.id)

    @classmethod
    def tearDownClass(cls):
        cls.car.delete()
        cls.user.delete()

    def test_get_car_and_check_content(self):
        response = self.client.get(
            reverse('shopapp:car_details', kwargs={'pk': self.car.pk})
        )
        self.assertContains(response, self.car.name)


class CarsListViewTestCase(TestCase):
    fixtures = [
        'group-fixture.json',
        'user-fixture.json',
        'cars-fixture.json',
    ]

    def test_cars(self):
        response = self.client.get(reverse('shopapp:cars_list'))
        self.assertQuerysetEqual(
            qs=Cars.objects.filter(archived=False).all(),
            values=(c.pk for c in response.context['cars']),
            transform=lambda c: c.pk,
        )
        self.assertTemplateUsed(response, 'shopapp/cars_list.html')


class OrdersListViewTestCase(TestCase):

    @classmethod
    def setUpClass(cls):
        cls.credentials = dict(username='testname', password='testpass')
        cls.user = User.objects.create_user(**cls.credentials)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()

    def setUp(self) -> None:
        self.client.force_login(self.user)

    def test_orders_view(self):
        response = self.client.get(reverse('shopapp:orders_list'))
        self.assertContains(response, 'Orders')

    def test_orders_view_not_authenticated(self):
        self.client.logout()
        response = self.client.get(reverse('shopapp:orders_list'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(str(settings.LOGIN_URL), response.url)


class OrderDetailViewTestCase(TestCase):

    @classmethod
    def setUpClass(cls):
        cls.user = User.objects.create(username='username', password='qwerty')
        permission_order = Permission.objects.get(codename='view_order')
        cls.user.user_permissions.add(permission_order)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()

    def setUp(self) -> None:
        self.client.force_login(self.user)
        self.order = Order.objects.create(
            purchase_city='Baku',
            promo_code='baku123',
            user=self.user)

    def tearDown(self) -> None:
        self.order.delete()

    def test_order_details(self):
        response = self.client.get(reverse(
            'shopapp:order_details',
            kwargs={'pk': self.order.pk})
        )
        self.assertContains(response, self.order.purchase_city)
        self.assertContains(response, self.order.promo_code)
        self.assertTrue(self.order.pk)


class CarsExportViewTestCase(TestCase):
    fixtures = [
        'group-fixture.json',
        'user-fixture.json',
        'cars-fixture.json',
    ]

    def test_get_cars_view(self):
        response = self.client.get(
            reverse('shopapp:cars_export'),
        )

        self.assertEqual(response.status_code, 200)
        cars = Cars.objects.order_by('pk').all()
        expected_data = [
            {
                'pk': car.pk,
                'name': car.name,
                'price': str(car.price),
                'archived': car.archived,
            }
            for car in cars
        ]
        cars_data = response.json()
        self.assertEqual(
            cars_data['cars'],
            expected_data
        )
