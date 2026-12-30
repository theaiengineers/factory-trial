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

    def test_feet_to_inches(self):
        self.assertAlmostEqual(length.feet_to_inches(1), 12)
        self.assertAlmostEqual(length.feet_to_inches(2.5), 30)

    def test_furlongs(self):
        self.assertAlmostEqual(length.furlongs_to_metres(1), 201.168)
        self.assertAlmostEqual(length.furlongs_to_metres(8), 1609.344)

    def test_inches_to_cm(self):
        self.assertAlmostEqual(length.inches_to_cm(1), 2.54)
        self.assertAlmostEqual(length.inches_to_cm(10), 25.4)
        self.assertAlmostEqual(length.inches_to_cm(0), 0)

    def test_inches_to_cm_rejects_text(self):
        with self.assertRaises(TypeError):
            length.inches_to_cm('3')

    def test_miles_to_feet_rejects_text(self):
        with self.assertRaises(TypeError):
            length.miles_to_feet('3')

    def test_parse_units(self):
        self.assertAlmostEqual(length.parse_length('3 km'), 3000)
        self.assertAlmostEqual(length.parse_length('7 m'), 7)
        self.assertAlmostEqual(length.parse_length('1 mi'), 1609.344)
        self.assertAlmostEqual(length.parse_length('10 ft'), 3.048)
        self.assertAlmostEqual(length.parse_length('1 nmi'), 1852)

    def test_parse_case_and_spaces(self):
        self.assertAlmostEqual(length.parse_length('3km'), 3000)
        self.assertAlmostEqual(length.parse_length('3KM'), 3000)
        self.assertAlmostEqual(length.parse_length('  2.5 MI '), 4023.36)

    def test_parse_decimal_comma(self):
        self.assertAlmostEqual(length.parse_length('2,5 km'), 2500)

    def test_parse_ambiguous_comma_refused(self):
        for bad in ['1,000 km', '12,345 m']:
            with self.assertRaisesRegex(ValueError, 'ambiguous'):
                length.parse_length(bad)

    def test_parse_comma_still_works(self):
        self.assertAlmostEqual(length.parse_length('2,50 km'), 2500)
        self.assertAlmostEqual(length.parse_length('0,125 km'), 125)

    def test_parse_bad_values(self):
        for bad in ['-3 km', '3 parsecs', '3', '', 'km', 'abc', '1.2.3 km']:
            with self.assertRaises(ValueError):
                length.parse_length(bad)

    def test_parse_messages_name_the_problem(self):
        with self.assertRaisesRegex(ValueError, 'negative'):
            length.parse_length('-3 km')
        with self.assertRaisesRegex(ValueError, 'unknown unit'):
            length.parse_length('3 parsecs')
        with self.assertRaisesRegex(ValueError, 'missing unit'):
            length.parse_length('3')

    def test_parse_rejects_non_text(self):
        for bad in [3, 2.5, None, b'3 km']:
            with self.assertRaises(TypeError):
                length.parse_length(bad)

