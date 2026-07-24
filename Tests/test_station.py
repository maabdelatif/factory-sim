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
