# El Buen Mandado

## Módulo 60 – Django Templates II

Proyecto de comercio electrónico desarrollado con Django
y Docker como parte de la formación de Desarrollador
Full Stack Python en EBAC.

## Actividades realizadas

- Implementación de filtros en Django Templates.
- Uso de los filtros capfirst, floatformat y default.
- Recorrido de productos mediante ciclos for.
- Uso de forloop.counter para obtener el número de iteración.
- Aplicación del filtro divisibleby para distinguir iteraciones pares.
- Alternancia de colores en las tarjetas de productos.
- Herencia de plantillas mediante extends y block.
- Creación de una plantilla reutilizable para los productos.
- Uso de include con variables.
- Comprobación de las migraciones aplicadas.
- Verificación del funcionamiento desde el navegador.

## Tecnologías utilizadas

- Python
- Django
- Django Templates
- Django ModelForm
- Docker
- Docker Compose
- HTML
- CSS
- JavaScript
- jQuery
- Ajax
- Chart.js

## Ejecución del proyecto

Si no existe el archivo .env, crearlo a partir de .env.example.

Iniciar los contenedores:

```bash
docker compose up -d
```

Aplicar las migraciones:

```bash
docker compose exec -w /app/src web python manage.py migrate
```

Comprobar las migraciones:

```bash
docker compose exec -w /app/src web python manage.py showmigrations
```

Crear un superusuario:

```bash
docker compose exec -w /app/src web python manage.py createsuperuser
```

Acceder a la página de inicio:

http://localhost:8000/

Acceder al formulario de registro:

http://localhost:8000/register/

Acceder al administrador:

http://localhost:8000/admin/

Acceder al listado de productos:

http://localhost:8000/products/

Acceder a los productos del usuario:

http://localhost:8000/my-products/

Acceder a la página de ventas:

http://localhost:8000/ventas/

Acceder a la gráfica de ventas:

http://localhost:8000/ventas/grafica/

Detener los contenedores:

```bash
docker compose stop
```