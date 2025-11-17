import unittest
import math
import area


class TestArea(unittest.TestCase):
	# Circle
	def test_circle(self):
		self.assertAlmostEqual(area.circle(2), math.pi * (2 ** 2), places=7)
		self.assertAlmostEqual(area.circle(1.5), math.pi * (1.5 ** 2), places=7)
		with self.assertRaises(TypeError):
			area.circle(0)
		with self.assertRaises(TypeError):
			area.circle(-1)
		with self.assertRaises(ValueError):
			area.circle("a")

	# Square
	def test_square(self):
		self.assertEqual(area.square(3), 9)
		self.assertAlmostEqual(area.square(2.5), 2.5 ** 2)
		with self.assertRaises(TypeError):
			area.square(0)
		with self.assertRaises(TypeError):
			area.square(-2)
		with self.assertRaises(ValueError):
			area.square("x")

	# Rectangle
	def test_rectangle(self):
		self.assertEqual(area.rectangle(2, 3), 6)
		self.assertAlmostEqual(area.rectangle(2.5, 4.0), 2.5 * 4.0)
		with self.assertRaises(TypeError):
			area.rectangle(0, 2)
		with self.assertRaises(TypeError):
			area.rectangle(-1, 5)
		with self.assertRaises(ValueError):
			area.rectangle(2, "b")

	# Triangle
	def test_triangle(self):
		self.assertEqual(area.triangle(3, 4), 0.5 * 3 * 4)
		self.assertAlmostEqual(area.triangle(2.5, 4.0), 0.5 * 2.5 * 4.0)
		with self.assertRaises(TypeError):
			area.triangle(0, 3)
		with self.assertRaises(TypeError):
			area.triangle(3, -2)
		with self.assertRaises(ValueError):
			area.triangle("b", 2)


if __name__ == "__main__":
	unittest.main()

