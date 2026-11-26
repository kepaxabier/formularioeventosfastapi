import re

from pydantic import BaseModel, field_validator

PATRON_TELEFONO = re.compile(r"^\+?\d{1,14}$")


class ClienteCreate(BaseModel):
    telefono: str
    nombre: str
    apellido: str

    @field_validator("telefono", "nombre", "apellido", mode="before")
    @classmethod
    def limpiar(cls, valor):
        return valor.strip() if isinstance(valor, str) else valor

    @field_validator("telefono")
    @classmethod
    def validar_telefono(cls, valor: str) -> str:
        if not valor:
            raise ValueError("El teléfono es obligatorio.")
        if len(valor) > 15 or not PATRON_TELEFONO.match(valor):
            raise ValueError(
                "El teléfono solo puede contener dígitos (con un '+' inicial opcional) "
                "y un máximo de 15 caracteres."
            )
        return valor

    @field_validator("nombre")
    @classmethod
    def validar_nombre(cls, valor: str) -> str:
        if not valor:
            raise ValueError("El nombre es obligatorio.")
        if len(valor) > 255:
            raise ValueError("El nombre no puede superar los 255 caracteres.")
        return valor

    @field_validator("apellido")
    @classmethod
    def validar_apellido(cls, valor: str) -> str:
        if not valor:
            raise ValueError("El apellido es obligatorio.")
        if len(valor) > 255:
            raise ValueError("El apellido no puede superar los 255 caracteres.")
        return valor
