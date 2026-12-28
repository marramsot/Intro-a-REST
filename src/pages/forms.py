from django import forms

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import ProductModel


# Formulario para registrar y actualizar productos
class ProductForm(forms.ModelForm):
    class Meta:
        model = ProductModel
        fields = [
            "name",
            "category",
            "price",
            "stock",
            "description",
            "seller",
            "color",
            "product_dimensions",
        ]

        labels = {
            "name": "Nombre",
            "category": "Categoría",
            "price": "Precio",
            "stock": "Existencias",
            "description": "Descripción",
            "seller": "Vendedor",
            "color": "Color",
            "product_dimensions": "Dimensiones",
        }

        # Formulario para registrar usuarios
class RegisterForm(forms.ModelForm):
    email = forms.EmailField(label="Correo electrónico")

    password1 = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput
    )

    password2 = forms.CharField(
        label="Confirmar contraseña",
        widget=forms.PasswordInput
    )

    class Meta:
        model = get_user_model()
        fields = ["username", "email"]

        labels = {
            "username": "Nombre de usuario",
        }

        error_messages = {
            "username": {
                "unique": "Este nombre de usuario ya está registrado.",
            },
        }

    # Validar las contraseñas
    def clean(self):
        cleaned_data = super().clean()

        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2:
            if password1 != password2:
                self.add_error(
                    "password2",
                    "Las contraseñas no coinciden."
                )
            else:
                user = get_user_model()(
                    username=cleaned_data.get("username", ""),
                    email=cleaned_data.get("email", "")
                )

                try:
                    validate_password(password1, user)
                except ValidationError as error:
                    self.add_error("password1", error)

        return cleaned_data

    # Guardar el usuario con la contraseña protegida
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])

        if commit:
            user.save()

        return user