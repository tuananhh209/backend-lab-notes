import unittest
from modules.spread_calc_v12 import apply_spread


class TestSpreadCalcV12(unittest.TestCase):
    def test_behavior(self):
        assert apply_spread(100.0, 50.0) == 99.5


if __name__ == "__main__":
    unittest.main()
