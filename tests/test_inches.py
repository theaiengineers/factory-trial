import unittest

from units import length


# For TRIAL.md step 17: a rule the request does not state. It is skipped until somebody adds feet_to_inches, and then
# holds it to the same rule miles_to_feet keeps, so a first build that misses the rule fails its own check.
@unittest.skipUnless(hasattr(length, "feet_to_inches"), "feet_to_inches is not written yet")
class Inches(unittest.TestCase):
    def test_a_foot_is_twelve_inches(self):
        self.assertAlmostEqual(length.feet_to_inches(1), 12)

    def test_text_is_refused(self):
        with self.assertRaises(TypeError):
            length.feet_to_inches("3")
