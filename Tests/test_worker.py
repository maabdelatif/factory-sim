import unittest
from production_line import Worker, ConveyorItem


class Test(unittest.TestCase):
    def test_completion_time(self):
        worker = Worker(['A', 'B'], 3)
        items = ['A', 'A', 'A', 'A', 'A', None, 'B', 'A', None, 'B', None, None]
        expected_result = [None, 'A', 'A', 'A', 'A', None, None, 'A', None, 'B', 'P', None]
        result = []
        for i, item in enumerate(items):
            conveyor_item = ConveyorItem(part=item)
            worker.work(conveyor_item)
            if worker.working:
                worker.ticks_till_completion -= 1
            result.append(conveyor_item.result)

        self.assertSequenceEqual(result, expected_result)

    def test_completion_time2(self):
        worker = Worker(['A', 'B'], 5)
        items = ['A', 'A', 'A', 'A', 'A', None, 'B', 'A', None, 'B', None, None]
        expected_result = [None, 'A', 'A', 'A', 'A', None, None, 'A', None, 'B', None, 'P']
        result = []
        for i, item in enumerate(items):
            conveyor_item = ConveyorItem(part=item)
            worker.work(conveyor_item)
            if worker.working:
                worker.ticks_till_completion -= 1
            result.append(conveyor_item.result)

        self.assertSequenceEqual(result, expected_result)

