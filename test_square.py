import unittest
from square import perimeter, area, e

class SquareTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10)

        self.assertEqual(res, 100)

    def test_square_mul(self):
        res = area(0)

        self.assertEqual(res, e)

    def test_area_negative_sides(self):
        res = area(-100)
        self.assertEqual(res, e)

    def test_zero_mul_perimeter(self):
        res = perimeter(10)

        self.assertEqual(res, 40)

    def test_square_mul_perimeter(self):
        res = perimeter(0)

        self.assertEqual(res, e)

    def test_area_negative_sides_perimeter(self):
        res = perimeter(-100)
        self.assertEqual(res, e)