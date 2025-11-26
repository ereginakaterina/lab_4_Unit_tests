import unittest
from circle import area, perimeter, e

class CircleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(5)

        self.assertEqual(res, 78.53981633974483)

    def test_square_mul(self):
        res = area(0)

        self.assertEqual(res, e)

    def test_area_negative_sides(self):
        res = area(-100)
        self.assertEqual(res, e)

    def test_zero_mul_perimeter(self):
        res = perimeter(5)

        self.assertEqual(res, 31.415926535897932)

    def test_square_mul_perimeter(self):
        res = perimeter(0)

        self.assertEqual(res, e)

    def test_area_negative_sides_perimeter(self):
        res = perimeter(-100)
        self.assertEqual(res, e)