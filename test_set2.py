import unittest
from questions_set2 import *

class TestSetTwo(unittest.TestCase):

    def test_group_animals(self):
        data = [
            {"name": "Lion", "type": "Mammal"},
            {"name": "Eagle", "type": "Bird"},
            {"name": "Tiger", "type": "Mammal"}
        ]
        expected = {
            "Mammal": ["Lion", "Tiger"],
            "Bird": ["Eagle"]
        }
        self.assertEqual(group_animals(data), expected)

    def test_check_sequence(self):
        self.assertEqual(check_sequence([1, 2, 3, 1, 2, 3, 4]), 4)
        self.assertEqual(check_sequence([9, 8, 7]), 1)

    def test_adjust_balance(self):
        self.assertEqual(adjust_balance(10, 2), 100)
        self.assertEqual(adjust_balance(10, 5), (10*5) + 20 + 15)

    def test_classify_numbers(self):
        self.assertEqual(
            classify_numbers([120, 75, 30]),
            ["High", "Medium", "Low"]
        )

    def test_filter_prices(self):
        self.assertEqual(
            filter_prices([10, 20, 150, 600, -5]),
            [20, 150]
        )

    def test_scan_temperatures(self):
        self.assertEqual(
            scan_temperatures([30, 35, 45]),
            "Stopped at 45"
        )
        self.assertEqual(
            scan_temperatures([20, 25, 30]),
            "All temperatures safe"
        )


if __name__ == "__main__":
    unittest.main()
