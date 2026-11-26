# Registro de invitados a un evento

Aplicación web desarrollada con **FastAPI** y plantillas **Jinja2** para registrar clientes (alumnos) en una base de datos **MySQL**.

Un formulario solicita teléfono, nombre y apellido. Al enviarlo, el servidor guarda los datos en la tabla `clientes` siempre que el teléfono no esté ya registrado. En caso contrario muestra un mensaje de error.

## Requisitos

- Python 3.12 o superior
- [uv](https://docs.astral.sh/uv/)
- Servidor MySQL en local con el usuario `lsi` (con permisos para crear la base de datos `invitados`)

## Estructura

```
formularioeventos/
├── pyproject.toml
├── script.sql                  # creación de la BD y la tabla
├── .env / .env.example         # configuración de la conexión
└── app/
    ├── main.py                 # aplicación FastAPI y manejadores de errores globales
    ├── config.py               # lectura de variables de entorno
    ├── database/connection.py  # conexión con mysql-connector-python
    ├── models/cliente.py       # modelo Cliente (reflejo de la tabla)
    ├── schemas/cliente.py      # validación con Pydantic
    ├── services/cliente_service.py  # lógica de negocio y detección de duplicados
    ├── routers/cliente_router.py    # rutas GET / y POST /registrar
    └── templates/              # base.html, formulario.html, error.html
```

## Puesta en marcha

1. Instalar dependencias:

   ```bash
   uv sync
   ```

2. Configurar la conexión. Copiar `.env.example` a `.env` (si no existe) y sustituir `xxxxxx` por la contraseña real del usuario `lsi`:

   ```
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=lsi
   DB_PASSWORD=xxxxxx
   DB_NAME=invitados
   ```

3. Crear la base de datos y la tabla:

   ```bash
   mysql -u lsi -p < script.sql
   ```

   > **Atención:** el script ejecuta `DROP TABLE IF EXISTS clientes`, por lo que borra los datos existentes de esa tabla.

4. Arrancar la aplicación:

   ```bash
   uv run uvicorn app.main:app --reload
   ```

5. Abrir <http://127.0.0.1:8000>.

## Funcionamiento

| Ruta        | Método | Descripción                                   |
|-------------|--------|-----------------------------------------------|
| `/`         | GET    | Muestra el formulario                         |
| `/registrar`| POST   | Valida y guarda el cliente                    |

### Resultados posibles de `POST /registrar`

| Situación                        | Código | Mensaje                                          |
|----------------------------------|--------|--------------------------------------------------|
| Guardado correcto                | 200    | La información ha sido guardada correctamente.   |
| Datos inválidos                  | 422    | Lista de errores de validación                   |
| Teléfono ya registrado           | 409    | Error: el teléfono ya está registrado.           |
| Error de base de datos           | 500    | Error interno. Inténtelo de nuevo más tarde.     |

### Validación

- **Teléfono:** solo dígitos, con un `+` inicial opcional; máximo 15 caracteres.
- **Nombre y apellido:** obligatorios, máximo 255 caracteres.

## Gestión de errores

- El teléfono duplicado se detecta capturando el error 1062 de MySQL, apoyándose en la restricción `UNIQUE` de la tabla. Así se evitan condiciones de carrera.
- Los errores de conexión o SQL se registran en el log y el usuario solo ve un mensaje genérico.
- Hay manejadores globales para errores HTTP (por ejemplo 404) y excepciones no controladas, con páginas en español.
