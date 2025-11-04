from django.contrib import admin
from rest_framework.authtoken.models import Token
from django.urls import reverse
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import NetworkNode


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    """Админ-панель для NetworkNode."""
    list_display = ['name', 'id','country', 'city', 'supplier_link', 'debt']
    list_filter = ['city']
    actions = ['clear_debt']

    def supplier_link(self, obj):
        """Создает кликабельную ссылку на поставщика."""
        if obj.supplier:
            url = reverse("admin:network_networknode_change", args=[obj.supplier.pk])
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "-" # или mark_safe("&mdash;") для тире

    supplier_link.short_description = "Supplier"

    def clear_debt(self, request, queryset):
        """Admin action для обнуления задолженности."""
        queryset.update(debt=0)
    clear_debt.short_description = "Clear selected nodes' debt"
