import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), 28.2743338823)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.8495559215)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimeter(0), 0)

    def test_fractional_radius(self):
        self.assertAlmostEqual(circle.area(0.5), 0.7853981634)
        self.assertAlmostEqual(circle.perimeter(0.5), 3.1415926536)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)

    def test_fractional_side(self):
        self.assertEqual(square.area(1.5), 2.25)
        self.assertEqual(square.perimeter(1.5), 6)


class RectangleTestCase(unittest.TestCase):
    def test_unequal_sides(self):
        self.assertEqual(rectangle.area(3, 5), 15)
        self.assertEqual(rectangle.perimeter(3, 5), 16)

    def test_equal_sides(self):
        self.assertEqual(rectangle.area(10, 10), 100)
        self.assertEqual(rectangle.perimeter(10, 10), 40)

    def test_zero_side(self):
        self.assertEqual(rectangle.area(10, 0), 0)
        self.assertEqual(rectangle.area(0, 10), 0)
        self.assertEqual(rectangle.perimeter(10, 0), 20)
        self.assertEqual(rectangle.perimeter(0, 10), 20)

    def test_both_sides_zero(self):
        self.assertEqual(rectangle.area(0, 0), 0)
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_fractional_sides(self):
        self.assertEqual(rectangle.area(2.5, 1.5), 3.75)
        self.assertEqual(rectangle.perimeter(2.5, 1.5), 8)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(3, 5), 7.5)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_zero_base_or_height(self):
        self.assertEqual(triangle.area(0, 4), 0)
        self.assertEqual(triangle.area(4, 0), 0)

    def test_fractional_dimensions(self):
        self.assertEqual(triangle.area(2.5, 3), 3.75)
        self.assertEqual(triangle.perimeter(1.5, 2, 2.5), 6)

    def test_degenerate_triangle(self):
        self.assertEqual(triangle.perimeter(5, 10, 15), 30)
        self.assertEqual(triangle.perimeter(0, 3, 3), 6)
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_impossible_triangle(self):
        for sides in [(1, 2, 4), (1, 4, 2), (4, 1, 2)]:
            with self.subTest(sides=sides):
                with self.assertRaises(ValueError):
                    triangle.perimeter(*sides)


class InvalidLengthTestCase(unittest.TestCase):
    def test_invalid_length_in_each_argument(self):
        cases = [
            (-1, ValueError), (-0.5, ValueError), (float("nan"), ValueError),
            (float("inf"), ValueError), (float("-inf"), ValueError),
            ("3", TypeError), ("", TypeError), (None, TypeError),
            (True, TypeError), (False, TypeError), ([], TypeError),
        ]
        for value, error in cases:
            calls = [
                (circle.area, (value,)), (circle.perimeter, (value,)),
                (square.area, (value,)), (square.perimeter, (value,)),
                (rectangle.area, (value, 3)), (rectangle.area, (3, value)),
                (rectangle.perimeter, (value, 3)), (rectangle.perimeter, (3, value)),
                (triangle.area, (value, 3)), (triangle.area, (3, value)),
                (triangle.perimeter, (value, 3, 3)),
                (triangle.perimeter, (3, value, 3)),
                (triangle.perimeter, (3, 3, value)),
            ]
            for func, args in calls:
                with self.subTest(module=func.__module__, function=func.__name__, args=args):
                    with self.assertRaises(error):
                        func(*args)
