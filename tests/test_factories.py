"""Дымовые тесты фабрик фильтров."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from musiccli.factories import (
    create_bpm_filter,
    create_duration_filter,
    create_genre_filter,
    create_pipeline,
)

TRACKS = [
    {"title": "Believer", "genre": "Rock", "duration": 204, "bpm": 125},
    {"title": "Shape of You", "genre": "Pop", "duration": 240, "bpm": 96},
    {"title": "Numb", "genre": "Rock", "duration": 185, "bpm": 110},
]

class TestFactories(unittest.TestCase):
    def test_genre_filter(self):
        self.assertEqual(len(create_genre_filter("Rock")(TRACKS)), 2)

    def test_duration_filter(self):
        self.assertEqual(len(create_duration_filter(200)(TRACKS)), 1)

    def test_bpm_filter(self):
        self.assertEqual(len(create_bpm_filter(100, 140)(TRACKS)), 2)

    def test_pipeline(self):
        pipeline = create_pipeline(
            [create_genre_filter("Rock"), create_duration_filter(200)]
        )
        self.assertEqual(len(pipeline(TRACKS)), 1)

    def test_empty_input(self):
        self.assertEqual(create_genre_filter("Rock")([]), [])

if __name__ == "__main__":
    unittest.main()