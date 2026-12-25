"""Дымовые тесты класса MusicPipeline."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from musiccli.factories import create_duration_filter, create_genre_filter
from musiccli.pipeline import MusicPipeline

TRACKS = [
    {"title": "Believer", "genre": "Rock", "duration": 204, "bpm": 125},
    {"title": "Numb", "genre": "Rock", "duration": 185, "bpm": 110},
]

class TestMusicPipeline(unittest.TestCase):
    def test_process(self):
        pipeline = MusicPipeline(
            [create_genre_filter("Rock"), create_duration_filter(200)]
        )
        result = pipeline.process(TRACKS)
        self.assertEqual(len(result), 1)

    def test_len(self):
        pipeline = MusicPipeline([create_genre_filter("Rock")])
        self.assertEqual(len(pipeline), 1)

    def test_iter(self):
        filters = [create_genre_filter("Rock")]
        pipeline = MusicPipeline(filters)
        self.assertEqual(list(pipeline), filters)

if __name__ == "__main__":
    unittest.main()