# El Buen Mandado

## Módulo 59 – Forms

Proyecto de comercio electrónico desarrollado con Django
y Docker como parte de la formación de Desarrollador
Full Stack Python en EBAC.

## Actividades realizadas

- Creación de un ModelForm para el registro de usuarios.
- Integración del formulario con el modelo User de Django.
- Configuración de campos, etiquetas y widgets.
- Validación de nombres de usuario duplicados.
- Validación y confirmación de contraseñas.
- Almacenamiento seguro de contraseñas.
- Creación de la vista y URL de registro.
- Diseño de la plantilla HTML del formulario.
- Implementación de mensajes de error y confirmación.
- Pruebas de registro desde el navegador.
- Comprobación de los usuarios en Django Admin.

## Tecnologías utilizadas

- Python
- Django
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

Acceder a la página de ventas:

http://localhost:8000/ventas/

Acceder a la gráfica de ventas:

http://localhost:8000/ventas/grafica/

Detener los contenedores:

```bash
docker compose stop
```