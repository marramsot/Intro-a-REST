from rest_framework import serializers

from pages.models import ProductModel


# Serializador de productos
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductModel
        fields = [
            "id",
            "name",
            "category",
            "price",
            "stock",
            "description",
            "seller",
            "color",
            "product_dimensions",
        ]