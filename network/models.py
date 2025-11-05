from django.core.exceptions import ValidationError
from django.db import models

from products.models import Product


class NetworkNode(models.Model):
    """Модель узла иерархической сети поставщиков."""

    name = models.CharField(max_length=255, help_text="Название узла сети")
    email = models.EmailField(help_text="Контактный email узла")
    country = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    street = models.CharField(max_length=255)
    house_number = models.CharField(max_length=20)
    supplier = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="subordinates",
    )
    debt = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    products = models.ManyToManyField(Product, blank=True)

    def clean(self):
        """Проверяет самоссылку и циклические ссылки."""
        if self.supplier == self:
            raise ValidationError("Звено не может быть собственным поставщиком..")
        if self._has_circular_reference():
            raise ValidationError("Циклическая ссылка на поставщика запрещена.")

    def _has_circular_reference(self):
        """Проверяет наличие циклической ссылки в цепочке поставщиков."""
        visited = set()
        current = self.supplier
        while current:
            if current in visited:
                return True
            visited.add(current)
            current = current.supplier
        return False

    def get_level(self):
        """Вычисляет уровень узла в иерархии."""
        level = 0
        current = self.supplier
        while current:
            level += 1
            current = current.supplier
        return level

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Network Node"
        verbose_name_plural = "Network Nodes"
