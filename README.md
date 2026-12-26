# El Buen Mandado

## Módulo 57 - Registrando modelos en el Django Admin

Proyecto de comercio electrónico desarrollado con Django
y Docker como parte de la formación de Desarrollador
Full Stack Python en EBAC.

## Actividades realizadas

- Personalización del modelo Order.
- Creación de relaciones con el perfil de facturación,
  carrito y direcciones.
- Creación y aplicación de migraciones.
- Registro de modelos en Django Admin.

## Modelos registrados

- Order: gestión de pedidos.
- Address: almacenamiento de direcciones.
- BillingProfile: perfiles de facturación.
- Cart: carrito de compras.
- Product: información de productos.

## Tecnologías utilizadas

- Python
- Django
- Docker
- Docker Compose

## Ejecución del proyecto

Iniciar los contenedores:

```bash
docker compose up -d
```

Aplicar las migraciones:

```bash
docker compose exec -w /app/src web python manage.py migrate
```

Crear un superusuario:

```bash
docker compose exec -w /app/src web python manage.py createsuperuser
```

Acceder al administrador:

http://localhost:8000/admin/

Detener los contenedores:

```bash
docker compose stop
```