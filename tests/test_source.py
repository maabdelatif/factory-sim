import unittest
from production_line import Source


class Test(unittest.TestCase):
    def test_source(self):
        parts = ['A', 'B', None]
        source = Source(parts=parts)
        for _ in range(10):
            self.assertIn(next(source), parts)

    def test_seed_is_reproducible(self):
        parts = ['A', 'B', None]
        a, b = Source(parts, seed=7), Source(parts, seed=7)
        self.assertEqual([next(a) for _ in range(50)], [next(b) for _ in range(50)])

    def test_is_iterator(self):
        source = Source(['A'])
        self.assertIs(iter(source), source)

    def test_rejects_empty_parts(self):
        with self.assertRaises(ValueError):
            Source([])
