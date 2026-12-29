# El Buen Mandado

## Módulo 61 – Intro a REST

Proyecto de comercio electrónico desarrollado con Django
y Docker como parte de la formación de Desarrollador
Full Stack Python en EBAC.

## Actividades realizadas

- Instalación y configuración de Django REST Framework.
- Creación de la aplicación api.
- Creación de un serializador para ProductModel.
- Implementación de una API REST mediante APIView.
- Implementación del método GET para consultar productos.
- Implementación del método POST para crear productos.
- Implementación del método PUT para actualizar productos.
- Implementación del método PATCH para actualizar campos específicos.
- Implementación del método DELETE para eliminar productos.
- Configuración de las URLs de la API.
- Intercambio de información en formato JSON.
- Validación de datos y uso de códigos de estado HTTP.
- Autenticación para la modificación de productos.
- Comprobación de las migraciones aplicadas.
- Pruebas de los métodos HTTP mediante Postman.
- Verificación de los cambios en la base de datos.

## Tecnologías utilizadas

- Python
- Django
- Django REST Framework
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
- JSON
- Postman

## Métodos HTTP de la API

| Método | Endpoint | Operación |
| --- | --- | --- |
| GET | /api/v1/products/ | Listar productos |
| GET | /api/v1/products/{id}/ | Consultar un producto |
| POST | /api/v1/products/ | Crear un producto |
| PUT | /api/v1/products/{id}/ | Actualizar un producto |
| PATCH | /api/v1/products/{id}/ | Actualizar parcialmente un producto |
| DELETE | /api/v1/products/{id}/ | Eliminar un producto |

## Ejecución del proyecto

Si no existe el archivo .env, crearlo a partir de .env.example.

Construir e iniciar los contenedores:

```bash
docker compose up -d --build
```

Comprobar la configuración del proyecto:

```bash
docker compose exec -w /app/src web python manage.py check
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

Acceder a la API REST de productos:

http://localhost:8000/api/v1/products/

Para realizar las pruebas de creación, actualización y eliminación
desde Postman, utilizar Basic Auth con las credenciales del usuario
autorizado en el entorno local de desarrollo.

Detener los contenedores:

```bash
docker compose stop
```