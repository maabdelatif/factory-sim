#!/usr/bin/env python3
import random
from collections import Generator


class ConveyorItem:
    """ A class that represents an item on the conveyor slot.

        Its acts as a semaphore to ensure that only a single worker can operate on it.
        If it is used, then no one other worker can work on it.
        A worker can peek to see if it can be used"""

    def __init__(self, part):
        self.used = False
        self.part = part
        self.result = part

    def peek(self):
        return self.part

    def replace_with(self, result):
        self.result = result
        self.used = True


class Worker:
    """ Worker class that picks up an item from the conveyor belt"""

    def __init__(self, product_parts, ticks_required_for_completion):
        self.cache = []
        self.required_parts = product_parts
        self.ticks_till_completion = ticks_required_for_completion
        self.ticks_required_for_completion = ticks_required_for_completion
        self.working = False

    def work(self, conveyor_item):
        # see if we can use it
        item = conveyor_item.peek()
        # if we are finished working and we can place an item
        if self.ticks_till_completion <= 0 and item is None:
            # reset worker
            self.working = False
            self.ticks_till_completion = self.ticks_required_for_completion
            self.cache = []
            conveyor_item.replace_with('P')
        # Pick item if it is required and we are not in possession of it
        elif item not in self.cache and item in self.required_parts:
            self.cache.append(item)
            # If we have all the parts we can start working
            if set(self.cache) == set(self.required_parts):
                self.working = True
            # Simulate item picking by passing on nothing
            conveyor_item.replace_with(None)


class Station:
    """ Class that houses workers and passes them conveyor items if they have not been used"""

    def __init__(self, prototype_worker, workers_per_station):
        # Generate new workers for each station using prototype worker
        self.workers = [Worker(prototype_worker.required_parts,
                               prototype_worker.ticks_required_for_completion) for _ in range(workers_per_station)]

    def action(self, item):
        conveyor_item = ConveyorItem(part=item)
        for worker in self.workers:
            if worker.working:
                worker.ticks_till_completion -= 1
            if not conveyor_item.used:
                worker.work(conveyor_item)

        if conveyor_item.used:
            return conveyor_item.result
        else:
            return item


class Sink:
    """ Class that wraps a coroutine and prints a report of all sunk items"""

    def __init__(self):
        self.data = {}

    def run(self):
        while True:
            item = (yield)
            if item in self.data:
                self.data[item] += 1
            else:
                self.data[item] = 1

    def report(self):
        print(self.data)


class Source(Generator):
    """ Class that wraps a generator and produces random items from given list"""

    def __init__(self, parts):
        self.parts = parts

    def send(self, ignored_arg):
        # Assume this is an produces an equal chance of any parts
        return random.choice(self.parts)

    def throw(self, type=None, value=None, traceback=None):
        raise StopIteration


class Conveyor:
    """Link a source, some worker stations and a sink to form a conveyor belt."""

    def __init__(self, source, sink, product, stations, workers_per_station=2, workers_turnaround_time=4):
        # Fill slots with non items till source kicks off
        self.slots = [None] * stations
        self.source = source
        self.sink = sink
        self.product = product
        self.workers_per_station = workers_per_station
        self.workers_turnaround_time = workers_turnaround_time

    def generate_stations(self):
        stations = {}
        for i in range(len(self.slots)):
            stations[i] = Station(
                            prototype_worker=Worker(product_parts=self.product,
                                                    ticks_required_for_completion=self.workers_turnaround_time),
                            workers_per_station=self.workers_per_station)
        return stations

    def run(self, steps):
        # Get workers
        stations = self.generate_stations()
        # Prime sink since it is a coroutine
        sink = self.sink.run()
        sink.send(None)
        for t in range(steps):
            # Run the belt a step by generating new item at the beginning, last item falls off
            self.slots = [next(self.source)] + self.slots[:-1]
            # Each station works on a slot
            for i, item in enumerate(self.slots):
                self.slots[i] = stations[i].action(item)
            # Send the output to sink
            sink.send(self.slots[-1])
        self.sink.report()


def main():
    product = ['A', 'B']
    Conveyor(source=Source(product + [None]),
             sink=Sink(),
             product=product,
             stations=3)\
        .run(steps=100)


if __name__ == '__main__':
    main()
