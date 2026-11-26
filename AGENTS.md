# AGENTS.md

Aplicación FastAPI + Jinja2 que registra clientes en MySQL (base `invitados`, tabla `clientes`). Ver `README.md` para la puesta en marcha.

## Comandos

- Instalar dependencias: `uv sync`
- Añadir una dependencia: `uv add <paquete>` (no editar `pyproject.toml` a mano para eso)
- Arrancar en desarrollo: `uv run uvicorn app.main:app --reload`
- Crear BD y tabla: `mysql -u lsi -p < script.sql` (borra la tabla `clientes` por el `DROP TABLE`)

No hay suite de tests ni linter configurados.

## Arquitectura

Código en `app/`, separado por capas. Mantener esta separación:

- `routers/`: rutas HTTP; recogen el formulario, llaman al servicio y renderizan la plantilla. Sin SQL.
- `schemas/`: validación Pydantic de la entrada.
- `services/`: lógica de negocio y acceso a MySQL; define las excepciones `TelefonoDuplicadoError` y `ErrorBaseDatos`.
- `models/`: dataclasses que reflejan las tablas.
- `database/`: creación de conexiones con `mysql-connector-python`.
- `templates/`: plantillas Jinja2 (`base.html`, `formulario.html`, `error.html`).
- `config.py`: lee la configuración de `.env`.

## Convenciones

- Interfaz, mensajes y comentarios de cara al usuario en **español**.
- Plantillas en HTML plano, **sin CSS**.
- Usar siempre consultas parametrizadas (`%s`); nunca formatear SQL con datos del usuario.
- Cerrar siempre cursor y conexión (`try/finally`).
- Los duplicados de teléfono se detectan capturando el errno 1062 (`errorcode.ER_DUP_ENTRY`), apoyándose en el `UNIQUE` de la tabla; no hacer un `SELECT` previo.
- Los errores de base de datos se registran con `logging` y al usuario solo se le muestra un mensaje genérico.
- `POST /registrar` devuelve 200 (éxito), 422 (validación), 409 (duplicado) o 500 (error de BD).
- `telefono` es `VARCHAR(15)`: el schema limita a 15 caracteres, de dígitos con `+` inicial opcional.

## Cuidado

- `.env` contiene credenciales y está en `.gitignore`. No subirlo ni copiar su contenido a otros archivos; `.env.example` lleva solo el placeholder `xxxxxx`.
- `script.sql` debe mantenerse tal cual lo especificó el usuario.
- `app/main.py` reutiliza `templates` de `routers/cliente_router.py` para las páginas de error.
