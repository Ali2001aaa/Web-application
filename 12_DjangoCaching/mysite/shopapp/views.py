from django.http import HttpResponse, HttpRequest, HttpResponseRedirect, JsonResponse
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.contrib.auth.models import Group
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.core.cache import cache

from .models import Cars, Order, CarsImage
from .forms import GroupForm, CarsForm


class ShopIndexView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        car_list = ['Cars', [
            'Mercedes', ['C-class', 'E-class', 'S-class'],
            'Mitsubishi', ['L-200', 'Lancer']
        ]
                    ]
        context = {
            'cars': car_list,
        }
        return render(request, 'shopapp/shop-index.html', context=context)


class GroupsListView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        context = {
            'form': GroupForm,
            'groups': Group.objects.prefetch_related('permissions').all(),
        }
        return render(request, 'shopapp/groups_list.html', context=context)

    def post(self, request: HttpRequest):
        form = GroupForm(request.POST)
        if form.is_valid():
            form.save()

        return redirect(request.path)


class CarsDetailsView(DetailView):
    template_name = 'shopapp/cars-details.html'
    queryset = Cars.objects.prefetch_related('images')
    context_object_name = 'cars'


class CarsListView(ListView):
    template_name = 'shopapp/cars_list.html'
    model = Cars
    queryset = Cars.objects.filter(archived=False)
    context_object_name = 'cars'


class CarsCreateView(LoginRequiredMixin, CreateView):
    model = Cars
    fields = 'name', 'price', 'description', 'discount', 'preview'
    success_url = reverse_lazy('shopapp:cars_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class CarsUpdateView(UserPassesTestMixin, UpdateView):
    model = Cars
    template_name_suffix = '_update_form'
    form_class = CarsForm

    def test_func(self):
        req_perms = [
            'shopapp.change_cars',
        ]
        if self.request.user == self.get_object().created_by:
            return self.request.user == self.get_object().created_by
        return self.request.user.has_perms(req_perms)

    def get_success_url(self):
        return reverse(
            'shopapp:car_details',
            kwargs={'pk': self.object.pk},
        )

    def form_valid(self, form):
        response = super().form_valid(form)
        for image in form.files.getlist("images"):
            CarsImage.objects.create(
                car=self.object,
                image=image,
            )
        return response


class CarsDeleteView(UserPassesTestMixin, DeleteView):
    model = Cars
    success_url = reverse_lazy('shopapp:cars_list')

    def test_func(self):
        req_perms = [
            'shopapp.delete_cars',
        ]
        if self.request.user == self.get_object().created_by:
            return self.request.user == self.get_object().created_by
        return self.request.user.has_perms(req_perms)

    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


class OrdersListView(LoginRequiredMixin, ListView):
    queryset = (
        Order.objects.select_related('user').prefetch_related('cars')
    )


class OrderDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shopapp.view_order'
    queryset = (
        Order.objects.select_related('user').prefetch_related('cars')
    )


class OrdersCreateView(CreateView):
    model = Order
    fields = 'purchase_city', 'promo_code', 'cars', 'user'
    success_url = reverse_lazy('shopapp:orders_list')


class OrdersUpdateView(UpdateView):
    model = Order
    fields = 'purchase_city', 'promo_code', 'cars', 'user'
    template_name_suffix = '_update_form'

    def get_success_url(self):
        return reverse(
            'shopapp:order_details',
            kwargs={'pk': self.object.pk},
        )


class OrdersDeleteView(DeleteView):
    model = Order
    success_url = reverse_lazy('shopapp:orders_list')


class CarsDataExportView(View):
    def get(self, request: HttpRequest) -> JsonResponse:
        cars = Cars.objects.order_by('pk').all()
        cars_data = [
            {
                'pk': car.pk,
                'name': car.name,
                'price': car.price,
                'archived': car.archived,
            }
            for car in cars
        ]
        return JsonResponse({'cars': cars_data})
