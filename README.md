# El Buen Mandado

## Módulo 56 - Modelos del e-commerce

Proyecto de comercio electrónico desarrollado con Django
y Docker como parte de la formación de Desarrollador
Full Stack Python en EBAC.

## Aplicaciones y modelos

- `order_manager`: gestión de pedidos.
- `address`: almacenamiento de direcciones.
- `billing_profile`: perfiles de facturación.
- `cart`: carrito de compras.
- `product`: información de productos.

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

Crear las migraciones:

```bash
docker compose exec -w /app/src web python manage.py makemigrations
```

Aplicar las migraciones:

```bash
docker compose exec -w /app/src web python manage.py migrate
```

Acceder al proyectop:

http://localhost:8000

Detener los contenedores:

```bash
docker compose stop
```

## Créditos

Proyecto basado en la plantilla
[Docker Django Example](https://github.com/nickjj/docker-django-example)
de Nick Janetakis.

## Autora

Marisol Ramos Soto