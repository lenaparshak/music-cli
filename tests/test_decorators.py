import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from musiccli.decorators import count_calls, retry

class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def f(x):
            return x
        f(1)
        f(2)
        self.assertEqual(f.call_count, 2)

    def test_retry_success_after_fail(self):
        attempts = [0]

        @retry (times=3)
        def flaky():
            attempts[0] += 1
            if attempts[0] < 2:
                raise ValueError("Временная ошибка")
            return "ok"

        self.assertEqual(flaky(), "ok")
        self.assertEqual(attempts[0], 2)

    def test_retry_raises(self):
        times=2
        def always_fail():
            raise RuntimeError("fail")

        with self.assertRaises(RuntimeError):
            always_fail()