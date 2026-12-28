from django.urls import path
from . import views


urlpatterns = [
    path("", views.ventas, name="ventas"),
    path(
        "cart/add/<int:product_id>/",
        views.add_to_cart,
        name="add_to_cart"
    ),
    path(
        "order/",
        views.process_order,
        name="process_order"
    ),

        path(
        "grafica/",
        views.grafica_ventas,
        name="grafica_ventas"
    ),
    path(
        "grafica/datos/",
        views.SalesAjaxView.as_view(),
        name="sales_data"
    ),
]