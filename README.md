# Production Line

A small simulation of a factory production line: a conveyor belt moves items past a
series of worker stations that assemble parts into a finished product, which is then
tallied by a sink.

## Overview

The simulation models four kinds of actors:

- **Source** — produces a random stream of parts (or `None` for an empty slot) to
  feed onto the belt.
- **Conveyor** — a belt of fixed length (`stations`). Each tick, a new item enters
  at the front, every station gets a chance to act on the slot in front of it, and
  the item at the far end falls off into the sink.
- **Station** — a group of `Worker`s. On each tick, every busy worker's countdown
  ticks down, and (if the belt slot hasn't already been claimed this tick) the
  station lets its next idle worker try to use the item in that slot.
- **Worker** — picks up parts it needs from the belt (leaving `None` behind to
  simulate removing the item), and once it has collected every required part it
  "works" for `ticks_required_for_completion` ticks. When done, it places a
  finished product (`'P'`) onto the belt.
- **Sink** — a coroutine that receives whatever falls off the end of the belt and
  keeps a count of each item type seen (parts that were never picked up, and
  finished products).

`ConveyorItem` acts as a semaphore for a single belt slot during a tick, ensuring
at most one worker can claim or fill it.

## Requirements

- Python 3, **older than 3.10** (the code imports `Generator` from `collections`,
  which was removed in Python 3.10 — see [Known issues](#known-issues)).

No third-party dependencies are required.

## Usage

Run the built-in demo, which builds a 3-station conveyor for a two-part product
(`'A'`, `'B'`) and runs it for 100 ticks, printing a report of everything that fell
off the belt:

```bash
python3 production_line.py
```

You can also build your own simulation:

```python
from production_line import Conveyor, Source, Sink

product = ['A', 'B']
conveyor = Conveyor(
    source=Source(product + [None]),
    sink=Sink(),
    product=product,
    stations=3,
    workers_per_station=2,
    workers_turnaround_time=4,
)
conveyor.run(steps=100)
```

## Running tests

```bash
python3 -m unittest discover -s Tests
```

## Known issues

- `production_line.py` imports `Generator` from `collections`. That alias was
  deprecated in Python 3.3 and removed in Python 3.10, so both the module and its
  tests currently fail to import on Python 3.10+. To run this project on a modern
  interpreter, change the import to `from collections.abc import Generator`.
