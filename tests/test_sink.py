import unittest
from production_line import Sink


class Test(unittest.TestCase):
    def test_sink_counts_items(self):
        sink = Sink()
        coroutine = sink.run()
        coroutine.send(None)
        for item in ['A', 'P', None, 'A', 'P', 'A']:
            coroutine.send(item)
        self.assertEqual(sink.data, {'A': 3, 'P': 2, None: 1})
