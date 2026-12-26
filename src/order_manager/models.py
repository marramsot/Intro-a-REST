from django.db import models
from cart.models import Cart
from address.models import Address
from billing_profile.models import BillingProfile


class Order(models.Model):
    STATUS_CHOICES = [
        ("created", "Creado"),
        ("paid", "Pagado"),
        ("shipped", "Enviado"),
        ("refunded", "Reembolsado"),
    ]

    cart = models.OneToOneField(
        Cart, on_delete=models.PROTECT
    )
    billing_profile = models.ForeignKey(
        BillingProfile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    shipping_address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="shipping_orders"
    )
    billing_address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="billing_orders"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="created"
    )
    shipping_total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
    total = models.DecimalField(max_digits=10, decimal_places=2)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Pedido {self.id}"