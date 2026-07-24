import unittest
import random
from production_line import Sink


class Test(unittest.TestCase):
    def test_sink(self):
        sink_class = Sink()
        sink_generator = sink_class.run()
        sink_generator.send(None)
        for _ in range(10):
            sink_generator.send(random.randint(0, 10))
            sink_class.report()
