import unittest
from src.orchestrator import plan


class TextInputTests(unittest.TestCase):
    def test_invalid_text_inputs(self):
        for city, interest in [(None, 'mixed'), (42, 'mixed'), ('indore', None), ('indore', [])]:
            with self.subTest(city=city, interest=interest):
                with self.assertRaises(ValueError):
                    plan(city, 1, 1, 2000, interest)

    def test_normalized_preference(self):
        self.assertEqual(plan(' Indore ', 1, 1, 2000, ' HISTORY '),
                         plan('indore', 1, 1, 2000, 'history'))
