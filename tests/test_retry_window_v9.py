import unittest
from modules.retry_window_v9 import next_backoff


class TestRetryWindowV9(unittest.TestCase):
    def test_behavior(self):
        assert next_backoff(3, 2.0) == 8.0


if __name__ == "__main__":
    unittest.main()
