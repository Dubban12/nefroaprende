"""Enums del Módulo Paciente (bitácora de alimentación para consulta)."""

from enum import Enum


class NoteStatus(str, Enum):
    """Estado de la nota: ¿ya se revisó en la cita?"""

    PENDING = "pendiente"
    RESOLVED = "resuelta"

    @property
    def label(self) -> str:
        return {"pendiente": "Pendiente para mi cita", "resuelta": "Resuelta en consulta"}[self.value]


class FoodContext(str, Enum):
    """Momento o contexto alimentario de la duda."""

    BREAKFAST = "desayuno"
    LUNCH = "almuerzo"
    DINNER = "cena"
    SNACK = "merienda"
    DRINK = "bebida"
    PRODUCT_LABEL = "etiqueta_producto"
    EATING_OUT = "comida_fuera"
    SUPPLEMENT = "suplemento"
    OTHER = "otro"

    @property
    def label(self) -> str:
        return {
            "desayuno": "Desayuno",
            "almuerzo": "Almuerzo",
            "cena": "Cena",
            "merienda": "Merienda / snack",
            "bebida": "Bebida",
            "etiqueta_producto": "Etiqueta de producto",
            "comida_fuera": "Comida fuera de casa",
            "suplemento": "Suplemento o vitamina",
            "otro": "Otro",
        }[self.value]
