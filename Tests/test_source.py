import unittest
from production_line import Source


class Test(unittest.TestCase):
    def test_source(self):
        parts = ['A', 'B', None]
        source = Source(parts=parts)
        for _ in range(10):
            self.assertTrue(next(source) in parts)
