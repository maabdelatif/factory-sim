import unittest
from production_line import Conveyor, Sink


class Test(unittest.TestCase):
    @staticmethod
    def generate_source(items):
        for item in items:
            yield item
        while True:
            yield None

    def test_product_completion(self):
        items = ['A', 'A', 'B', 'B', 'A', None, None, None]
        print()
        Conveyor(source=self.generate_source(items),
                 sink=Sink(),
                 product=['A', 'B'],
                 stations=3,
                 workers_per_station=1,
                 workers_turnaround_time=3) \
            .run(steps=9)

    def test_slot_progression(self):
        items = ['C']
        print()
        Conveyor(source=self.generate_source(items),
                 sink=Sink(),
                 product=['A', 'B'],
                 stations=3,
                 workers_per_station=1,
                 workers_turnaround_time=3) \
            .run(steps=3)
