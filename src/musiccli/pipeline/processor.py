"""Класс MusicPipeline: последовательное применение фильтров (Задание 4 ЛР8)."""

from typing import Any, Callable, Dict, Iterator, List

Track = Dict[str, Any]
TrackFilter = Callable[[List[Track]], List[Track]]

class MusicPipeline:
    """Применяет список фильтров к списку треков по порядку."""

    def __init__(self, filters: List[TrackFilter]) -> None:
        self._filters: List[TrackFilter] = list(filters)

    def process(self, tracks: List[Track], verbose: bool = False) -> List[Track]:
        """Применяет все фильтры и возвращает новый список треков."""
        current = list(tracks)
        for f in self._filters:
            name = getattr(f, "__name__", str(f))
            current = f(current)
            if verbose:
                print(f"[{name}] осталось треков: {len(current)}")
        if verbose:
            print(f"[FINAL] итого треков: {len(current)}")
        return current

    def __len__(self) -> int:
        return len(self._filters)

    def __iter__(self) -> Iterator[TrackFilter]:
        return iter(self._filters)


