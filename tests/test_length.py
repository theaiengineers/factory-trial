import unittest

from units import length


class Length(unittest.TestCase):
    def test_a_marathon(self):
        self.assertAlmostEqual(length.miles_to_km(26.21875), 42.195, places=3)

    def test_round_trip(self):
        self.assertAlmostEqual(length.km_to_miles(length.miles_to_km(3)), 3)

    def test_nautical_miles(self):
        self.assertAlmostEqual(length.nautical_miles_to_km(10), 18.52)
        self.assertAlmostEqual(length.km_to_nautical_miles(18.52), 10)

    def test_feet(self):
        self.assertAlmostEqual(length.feet_to_metres(10), 3.048)
        self.assertAlmostEqual(length.miles_to_feet(1), 5280)

    def test_miles_to_feet_rejects_text(self):
        with self.assertRaises(TypeError):
            length.miles_to_feet('3')

