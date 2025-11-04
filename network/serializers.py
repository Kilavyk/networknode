from rest_framework import serializers
from .models import NetworkNode
from products.models import Product


class ProductSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Product."""
    class Meta:
        model = Product
        fields = '__all__'


class NetworkNodeSerializer(serializers.ModelSerializer):
    """Сериализатор для модели NetworkNode."""
    products = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Product.objects.all(),
        required=False
    )
    supplier_name = serializers.CharField(
        source='supplier.name',
        read_only=True
    )

    class Meta:
        model = NetworkNode
        fields = '__all__'

    def update(self, instance, validated_data):
        """Обновляет объект, исключая поле 'debt' при PUT/PATCH."""
        validated_data.pop('debt', None)
        return super().update(instance, validated_data)

    def to_representation(self, instance):
        """Настраивает представление данных, включая вложенные продукты."""
        representation = super().to_representation(instance)
        representation['products'] = ProductSerializer(instance.products.all(), many=True).data
        return representation
