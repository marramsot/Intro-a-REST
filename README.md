# El Buen Mandado

## Módulo 58 – Gráfica de Ventas

Proyecto de comercio electrónico desarrollado con Django
y Docker como parte de la formación de Desarrollador
Full Stack Python en EBAC.

## Actividades realizadas

- Integración de Chart.js mediante CDN.
- Creación de una vista de ventas con Ajax.
- Consulta de ventas de los últimos siete días.
- Envío de datos en formato JSON.
- Configuración de URLs.
- Creación de una gráfica de barras.
- Acceso a la gráfica para usuarios administradores.

## Tecnologías utilizadas

- Python
- Django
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

Crear un superusuario:

```bash
docker compose exec -w /app/src web python manage.py createsuperuser
```

Acceder al administrador:

http://localhost:8000/admin/

Acceder a la página de ventas:

http://localhost:8000/ventas/

Acceder a la gráfica de ventas:

http://localhost:8000/ventas/grafica/

Detener los contenedores:

```bash
docker compose stop
```