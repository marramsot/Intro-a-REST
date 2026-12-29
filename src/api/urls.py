from django.urls import path

from .views import ProductAPIView


urlpatterns = [
    path(
        "products/",
        ProductAPIView.as_view(),
        name="api_products"
    ),
    path(
        "products/<int:pk>/",
        ProductAPIView.as_view(),
        name="api_product_detail"
    ),
]