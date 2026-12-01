import unittest

from units import mass


class Mass(unittest.TestCase):
    def test_stones_to_kg(self):
        self.assertAlmostEqual(mass.stones_to_kg(10), 63.5029318)

    def test_kg_to_stones(self):
        self.assertAlmostEqual(mass.kg_to_stones(63.5029318), 10)

    def test_round_trip(self):
        self.assertAlmostEqual(mass.kg_to_stones(mass.stones_to_kg(12.5)), 12.5)
