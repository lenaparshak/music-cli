"""Фабрики фильтров треков (Задание 1 ЛР8)."""

from .tracks import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
    create_pipeline,
)

__all__ = [
    "create_genre_filter",
    "create_duration_filter",
    "create_bpm_filter",
    "create_pipeline",
]