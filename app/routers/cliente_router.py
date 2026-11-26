from pathlib import Path

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError

from app.schemas.cliente import ClienteCreate
from app.services.cliente_service import (
    ErrorBaseDatos,
    TelefonoDuplicadoError,
    registrar_cliente,
)

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))


def _render(request: Request, status_code: int = 200, **contexto) -> HTMLResponse:
    return templates.TemplateResponse(
        request, "formulario.html", contexto, status_code=status_code
    )


@router.get("/", response_class=HTMLResponse)
async def mostrar_formulario(request: Request):
    return _render(request, valores={})


@router.post("/registrar", response_class=HTMLResponse)
def registrar(
    request: Request,
    telefono: str = Form(""),
    nombre: str = Form(""),
    apellido: str = Form(""),
):
    valores = {"telefono": telefono, "nombre": nombre, "apellido": apellido}

    try:
        datos = ClienteCreate(telefono=telefono, nombre=nombre, apellido=apellido)
    except ValidationError as exc:
        errores = [e["msg"].removeprefix("Value error, ") for e in exc.errors()]
        return _render(request, 422, valores=valores, errores=errores)

    try:
        registrar_cliente(datos)
    except TelefonoDuplicadoError:
        return _render(
            request,
            409,
            valores=valores,
            error="Error: el teléfono ya está registrado.",
        )
    except ErrorBaseDatos:
        return _render(
            request,
            500,
            valores=valores,
            error="Error interno. Inténtelo de nuevo más tarde.",
        )

    return _render(
        request,
        valores={},
        exito="La información ha sido guardada correctamente.",
    )
