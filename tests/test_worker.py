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

    def test_idle_worker_never_emits_product(self):
        # Regression: with zero turnaround an idle worker used to place 'P'
        # on any empty slot without having collected a single part.
        worker = Worker(['A', 'B'], 0)
        conveyor_item = ConveyorItem(part=None)
        worker.work(conveyor_item)
        self.assertFalse(conveyor_item.used)
        self.assertIsNone(conveyor_item.result)

    def test_zero_turnaround_completes_on_next_empty_slot(self):
        worker = Worker(['A', 'B'], 0)
        results = []
        for item in ['A', 'B', None, None]:
            conveyor_item = ConveyorItem(part=item)
            worker.work(conveyor_item)
            results.append(conveyor_item.result)
        self.assertSequenceEqual(results, [None, None, 'P', None])

    def test_ignores_parts_not_in_product(self):
        worker = Worker(['A', 'B'], 1)
        conveyor_item = ConveyorItem(part='C')
        worker.work(conveyor_item)
        self.assertFalse(conveyor_item.used)
        self.assertEqual(worker.cache, [])

    def test_rejects_negative_turnaround(self):
        with self.assertRaises(ValueError):
            Worker(['A', 'B'], -1)
