"""Carpetas permitidas dentro del bucket de Supabase Storage."""

from enum import Enum


class UploadFolder(str, Enum):
    FOOD_LABELS = "etiquetas"
