#!/usr/bin/env python3
"""CLI-утилита для работы с плейлистом (ЛР10, вариант 11 / Closure_5)."""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from musiccli.analyzers import Playlist
from musiccli.factories import (
    create_bpm_filter,
    create_duration_filter,
    create_genre_filter,
)
from musiccli.pipeline import MusicPipeline

VERSION = "1.0.0"
LOG_FILE = Path("data/app.log")

def write_log(message: str, level: str = "INFO") -> None:
    """Дописывает запись в data/app.log с временной меткой."""
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(f"[{stamp}] [{level}] {message}\n")

def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="music-cli",
        description="CLI-утилита для плейлиста (ЛР10, вариант 11 / Closure_5)",
        epilog=(
            "Примеры:\n"
            "  python main.py -i data/tracks.json --mode process --genre Rock -v\n"
            "  python main.py -i data/tracks.json --max-duration 200 --mode analyze\n"
            "  python main.py -i data/tracks.json --mode stats"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--input", "-i", required=True, help="Путь к входному JSON-файлу")
    parser.add_argument(
        "--output", "-o", default="data/output.json", help="Путь к выходному JSON-файлу"
    )
    parser.add_argument(
        "--mode",
        "-m",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы: process, analyze или stats",
    )
    parser.add_argument("--genre", type=str, default=None, help="Фильтр по жанру")
    parser.add_argument(
        "--max-duration", type=int, default=None, help="Максимальная длительность трека (сек)"
    )
    parser.add_argument("--min-bpm", type=int, default=None, help="Минимальный BPM")
    parser.add_argument("--max-bpm", type=int, default=None, help="Максимальный BPM")
    parser.add_argument("--verbose", "-v", action="store_true", help="Подробный вывод")
    return parser.parse_args()

def load_tracks(filepath: str) -> list:
    """Читает JSON-файл. Возвращает список треков или завершает с кодом 1/3."""
    path = Path(filepath)

    if not path.exists():
        print(f"Ошибка: файл '{filepath}' не найден")
        write_log(f"Файл не найден: {filepath}", "ERROR")
        sys.exit(1)

    if not path.is_file():
        print(f"Ошибка: '{filepath}' не является файлом")
        write_log(f"Путь не является файлом: {filepath}", "ERROR")
        sys.exit(1)

    try:
        text = path.read_text(encoding="utf-8")
    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла '{filepath}'")
        write_log(f"Нет прав на чтение: {filepath}", "ERROR")
        sys.exit(1)

    if not text.strip():
        print(f"Предупреждение: файл '{filepath}' пуст")
        write_log(f"Файл пуст: {filepath}", "WARNING")
        return []

    try:
        data = json.loads(text)
        if not isinstance(data, list):
            raise ValueError("ожидался список треков")
        return data
    except (json.JSONDecodeError, ValueError) as exc:
        print(f"Ошибка: невалидный JSON в '{filepath}': {exc}")
        write_log(f"Ошибка формата {filepath}: {exc}", "ERROR")
        sys.exit(3)

def save_tracks(filepath: str, tracks: list) -> None:
    """Сохраняет треки в JSON. Создаёт папку при необходимости."""
    path = Path(filepath)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(tracks, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    except PermissionError:
        print(f"Ошибка: нет прав на запись в '{filepath}'")
        write_log(f"Нет прав на запись: {filepath}", "ERROR")
        sys.exit(2)

def build_filters(args: argparse.Namespace) -> list:
    """Собирает фильтры только из тех аргументов, что указал пользователь."""
    filters = []
    if args.genre:
        filters.append(create_genre_filter(args.genre))
    if args.max_duration is not None:
        filters.append(create_duration_filter(args.max_duration))
    if args.min_bpm is not None or args.max_bpm is not None:
        low = args.min_bpm if args.min_bpm is not None else 0
        high = args.max_bpm if args.max_bpm is not None else 10000
        filters.append(create_bpm_filter(low, high))
    return filters

def mode_process(tracks: list, args: argparse.Namespace) -> list:
    """Режим process: прогоняет треки через конвейер фильтров."""
    filters = build_filters(args)
    if not filters:
        print("Предупреждение: фильтры не заданы — возвращаю исходные данные")
        return tracks
    pipeline = MusicPipeline(filters)
    return pipeline.process(tracks, verbose=args.verbose)

def mode_analyze(tracks: list, args: argparse.Namespace) -> list:
    """Режим analyze: применяет фильтры через Playlist и показывает историю."""
    playlist = Playlist(tracks)
    print(playlist)
    print(f"Треков изначально: {len(playlist)}")

    filters = build_filters(args)
    if not filters:
        print("Предупреждение: фильтры не заданы — история пуста")

    for f in filters:
        playlist(f)

    print("После фильтрации:")
    print(playlist)
    print(f"Треков осталось: {len(playlist)}")
    print(f"История операций: {playlist.history()}")
    return playlist.tracks

def mode_stats(tracks: list, args: argparse.Namespace) -> list:
    """Режим stats: выводит сводную статистику по плейлисту."""
    if not tracks:
        print("Плейлист пуст")
        return tracks

    genres = sorted({t.get("genre", "Неизвестно") for t in tracks})
    durations = [t.get("duration", 0) for t in tracks]
    bpms = [t.get("bpm", 0) for t in tracks]

    print("Статистика плейлиста:")
    print(f"  Всего треков: {len(tracks)}")
    print(f"  Уникальных жанров: {len(genres)} ({', '.join(genres)})")
    print(
        f"  Длительность: мин {min(durations)}, макс {max(durations)}, "
        f"сред {sum(durations) / len(durations):.0f} сек"
    )
    print(f"  BPM: мин {min(bpms)}, макс {max(bpms)}")
    return tracks

MODES = {
    "process": mode_process,
    "analyze": mode_analyze,
    "stats": mode_stats,
}

def main() -> int:
    """Точка входа CLI. Возвращает код выхода."""
    args = parse_args()

    print(f"music-cli v{VERSION}")
    write_log(f"Запуск music-cli v{VERSION}")
    write_log(f"Аргументы: {vars(args)}")

    print(f"Загрузка: {args.input}")
    tracks = load_tracks(args.input)
    print(f"Загружено треков: {len(tracks)}")
    write_log(f"Загружен файл: {args.input} ({len(tracks)} треков)")

    if args.verbose:
        print("Параметры запуска:")
        print(
            f"  mode={args.mode}, genre={args.genre}, max_duration={args.max_duration}, "
            f"min_bpm={args.min_bpm}, max_bpm={args.max_bpm}"
        )

    result = MODES[args.mode](tracks, args)
    save_tracks(args.output, result)
    print(f"Сохранено: {args.output}")
    write_log(f"Сохранён результат: {args.output} ({len(result)} треков)")
    write_log("Завершение работы")
    return 0

if __name__ == "__main__":
    sys.exit(main())