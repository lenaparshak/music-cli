"""Класс Playlist: хранение треков и история фильтров (Задание 3 ЛР8)."""

from typing import Any, Callable, Dict, List

Track = Dict[str, Any]
TrackFilter = Callable[[List[Track]], List[Track]]

class Playlist:
    """Хранит треки, применяет фильтры и ведёт историю операций."""

    def __init__(self, tracks: List[Track]) -> None:
        self._tracks: List[Track] = list(tracks)
        self._history: List[str] = []

    def __call__(self, filter_func: TrackFilter) -> None:
        """Применяет фильтр и записывает его имя в историю."""
        self._tracks = filter_func(self._tracks)
        name = getattr(filter_func, "__name__", str(filter_func))
        self._history.append(name)

    def __len__(self) -> int:
        return len(self._tracks)

    def __str__(self) -> str:
        preview = self._tracks[:3]
        lines = [
            f"  - {t.get('title', '?')} ({t.get('genre', '?')}, {t.get('duration', '?')} сек)"
            for t in preview
        ]
        result = "Плейлист:\n" + "\n".join(lines)
        if len(self._tracks) > 3:
            result += f"\n  ... и ещё {len(self._tracks) - 3}"
        return result

    def history(self) -> List[str]:
        """Возвращает список имён применённых фильтров."""
        return list(self._history)

    @property
    def tracks(self) -> List[Track]:
        """Возвращает копию текущего списка треков."""
        return list(self._tracks)





