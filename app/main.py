import logging

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.routers import cliente_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Registro de invitados al evento")
app.include_router(cliente_router.router)

templates = cliente_router.templates


@app.exception_handler(StarletteHTTPException)
async def manejar_http(request: Request, exc: StarletteHTTPException) -> HTMLResponse:
    mensaje = "Página no encontrada." if exc.status_code == 404 else "No se pudo procesar la solicitud."
    return templates.TemplateResponse(
        request, "error.html", {"mensaje": mensaje}, status_code=exc.status_code
    )


@app.exception_handler(Exception)
async def manejar_excepcion(request: Request, exc: Exception) -> HTMLResponse:
    logger.exception("Error no controlado")
    return templates.TemplateResponse(
        request,
        "error.html",
        {"mensaje": "Error interno. Inténtelo de nuevo más tarde."},
        status_code=500,
    )
