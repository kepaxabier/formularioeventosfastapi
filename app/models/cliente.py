from dataclasses import dataclass


@dataclass
class Cliente:
    nombre: str
    apellido: str
    telefono: str
    id: int | None = None
