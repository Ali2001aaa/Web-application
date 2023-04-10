from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest

from .models import Cars, Order, CarsImage
from .admin_mixins import ExportAsCSVMixin


class OrderInline(admin.TabularInline):
    model = Cars.orders.through


class CarsInline(admin.StackedInline):
    model = CarsImage

@admin.action(description='Archive products')
def mark_archived(model_admin: admin.ModelAdmin, request: HttpRequest, queryset: QuerySet):
    queryset.update(archived=True)


@admin.action(description='Unarchive products')
def mark_unarchived(model_admin: admin.ModelAdmin, request: HttpRequest, queryset: QuerySet):
    queryset.update(archived=False)


@admin.register(Cars)
class CarsAdmin(admin.ModelAdmin, ExportAsCSVMixin):
    actions = [
        mark_archived,
        mark_unarchived,
        'export_csv',
    ]
    inlines = [
        OrderInline,
        CarsInline
    ]
    list_display = 'pk', 'name', 'description_short', 'price', 'discount', 'archived'
    list_display_links = 'pk', 'name'
    ordering = 'pk',
    search_fields = 'name', 'description'
    fieldsets = [
        (None, {
           'fields': ('name', 'description')
        }),
        ('Price options', {
            'fields': ('price', 'discount'),
            'classes': ('wide', 'collapse'),
        }),
        ('Extra options', {
            'fields': ('archived',),
            'classes': ('collapse',),
            'description': "Extra options. Field 'archived' is for soft delete",
        }),
        ('Images', {
            'fields': ('preview', ),
        }),
    ]

    def description_short(self, obj: Cars) -> str:
        if len(obj.description) <= 50:
            return obj.description
        return obj.description[:50] + '...'


class CarsInline(admin.StackedInline):
    model = Order.cars.through


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [
        CarsInline,
    ]
    list_display = 'purchase_city', 'promo_code', 'created_at', 'user_verbose'

    def get_queryset(self, request):
        return Order.objects.select_related('user').prefetch_related('cars')

    def user_verbose(self, obj: Order) -> str:
        return obj.user.first_name or obj.user.username

