"""Дымовые тесты класса Playlist."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from musiccli.analyzers import Playlist
from musiccli.factories import create_genre_filter

TRACKS = [
    {"title": "Believer", "genre": "Rock", "duration": 204, "bpm": 125},
    {"title": "Shape of You", "genre": "Pop", "duration": 240, "bpm": 96},
]

class TestPlaylist(unittest.TestCase):
    def test_len(self):
        playlist = Playlist(TRACKS)
        self.assertEqual(len(playlist), 2)

    def test_call_filters(self):
        playlist = Playlist(TRACKS)
        playlist(create_genre_filter("Rock"))
        self.assertEqual(len(playlist), 1)

    def test_history(self):
        playlist = Playlist(TRACKS)
        playlist(create_genre_filter("Rock"))
        self.assertIn("genre_filter(Rock)", playlist.history())

    def test_str(self):
        playlist = Playlist(TRACKS)
        self.assertIn("Believer", str(playlist))

if __name__ == "__main__":
    unittest.main()