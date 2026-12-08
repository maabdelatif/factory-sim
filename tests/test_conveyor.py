import unittest
from production_line import Conveyor, Sink, Source


def generate_source(items):
    yield from items
    while True:
        yield None


def make_conveyor(source, workers_per_station=1, workers_turnaround_time=3):
    return Conveyor(source=source,
                    sink=Sink(),
                    product=['A', 'B'],
                    stations=3,
                    workers_per_station=workers_per_station,
                    workers_turnaround_time=workers_turnaround_time)


class Test(unittest.TestCase):
    def test_product_completion(self):
        items = ['A', 'A', 'B', 'B', 'A', None, None, None]
        result = make_conveyor(generate_source(items)).run(steps=9)
        self.assertEqual(result, {None: 7, 'P': 2})

    def test_unused_part_falls_off_belt(self):
        result = make_conveyor(generate_source(['C'])).run(steps=3)
        self.assertEqual(result, {None: 2, 'C': 1})

    def test_every_tick_sinks_one_item(self):
        result = make_conveyor(Source(['A', 'B', None], seed=1)).run(steps=50)
        self.assertEqual(sum(result.values()), 50)

    def test_run_returns_sink_data(self):
        conveyor = make_conveyor(generate_source(['A', 'B']))
        result = conveyor.run(steps=20)
        self.assertEqual(result, {None: 19, 'P': 1})
        self.assertEqual(result, conveyor.sink.data)

    def test_rerun_starts_fresh(self):
        conveyor = make_conveyor(generate_source(['C']))
        self.assertEqual(conveyor.run(steps=1), {None: 1})
        # 'C' is still mid-belt after the first run; a fresh run must not
        # carry it over, nor keep the previous sink counts.
        self.assertEqual(conveyor.run(steps=2), {None: 2})

    def test_seeded_runs_are_reproducible(self):
        first = make_conveyor(Source(['A', 'B', None], seed=42), 2, 4).run(steps=200)
        second = make_conveyor(Source(['A', 'B', None], seed=42), 2, 4).run(steps=200)
        self.assertEqual(first, second)
        self.assertGreater(first.get('P', 0), 0)

    def test_rejects_no_stations(self):
        with self.assertRaises(ValueError):
            Conveyor(source=generate_source([]), sink=Sink(), product=['A'], stations=0)
