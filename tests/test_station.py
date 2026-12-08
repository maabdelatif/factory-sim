import unittest
from production_line import Station, Worker


class Test(unittest.TestCase):
    def test_multiple_workers(self):
        worker = Worker(['A', 'B'], 1)
        stations = [Station(worker, 3) for _ in range(3)]
        items = ['A', 'A', 'A', 'A', 'A', None, 'B', 'A', None, 'B', None]
        result = []
        for i, item in enumerate(items):
            result.append(stations[(i//3)%3].action(item))
        expected_result = [None, None, None, None, None, None, None, None, 'P', None, 'P']
        self.assertSequenceEqual(result, expected_result)

    def test_multiple_stations(self):
        worker = Worker(['A', 'B'], 1)
        stations = [Station(worker, 2) for _ in range(3)]
        items = ['A', 'A', 'A', 'A', 'A', None, 'B', None, None, 'B', None]
        result = []
        for i, item in enumerate(items):
            result.append(stations[(i//3)%3].action(item))
        expected_result = [None, None, 'A', None, None, None, None, None, None, None, 'P']
        self.assertSequenceEqual(result, expected_result)

    def test_single_station(self):
        worker = Worker(['A', 'B'], 1)
        station = Station(worker, 2)
        items = ['A', 'A']
        result = []
        for i in range(2):
            result.append(station.action(items[i]))
        expected_result = [None, None]
        self.assertSequenceEqual(result, expected_result)

    def test_unused_part_passes_through(self):
        station = Station(Worker(['A', 'B'], 1), 2)
        self.assertEqual(station.action('C'), 'C')

    def test_workers_are_independent_copies(self):
        prototype = Worker(['A', 'B'], 1)
        station = Station(prototype, 2)
        station.action('A')
        self.assertEqual([w.cache for w in station.workers], [['A'], []])
        self.assertEqual(prototype.cache, [])
