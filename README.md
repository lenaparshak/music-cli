# music-cli

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

CLI-утилита для работы с плейлистом. Лабораторная работа №10, вариант **11 (Closure_5)**.

**Репозиторий:** https://github.com/USER/music-cli

## Предметная область и данные

Треки/плейлист. Входные данные — список словарей (`list[dict]`) с полями `title`, `genre`, `duration`, `bpm`.
Выбран формат **JSON**, так как каждая запись содержит несколько разнотипных полей.

## Структура проекта

```text
music-cli/
├── main.py
├── data/tracks.json
├── src/musiccli/
│   ├── factories/   # Задание 1 ЛР8
│   ├── decorators/  # Задание 2 ЛР8
│   ├── analyzers/   # Задание 3 ЛР8
│   └── pipeline/    # Задание 4 ЛР8
└── tests/