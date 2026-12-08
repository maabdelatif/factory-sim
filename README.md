# Production Line

A small simulation of a factory production line: a conveyor belt moves items past a
series of worker stations that assemble parts into a finished product, which is then
tallied by a sink.

## Overview

The simulation models four kinds of actors:

- **Source** — an iterator that produces a random stream of parts (or `None` for an
  empty slot) to feed onto the belt.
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

- Python 3.10 or newer. No third-party dependencies.

## Usage

Run the built-in demo, which builds a 3-station conveyor for a two-part product
(`'A'`, `'B'`), runs it for 100 ticks and prints a count of everything that fell
off the belt:

```bash
python3 -m production_line
```

Or install it (`pip install .`) and run `production-line`.

You can also build your own simulation. `Conveyor.run()` returns the sink's counts,
and passing a `seed` to `Source` makes a run reproducible:

```python
from production_line import Conveyor, Source, Sink

product = ['A', 'B']
conveyor = Conveyor(
    source=Source(product + [None], seed=42),
    sink=Sink(),
    product=product,
    stations=3,
    workers_per_station=2,
    workers_turnaround_time=4,
)
counts = conveyor.run(steps=100)   # e.g. {None: ..., 'P': ..., 'A': ..., 'B': ...}
```

Each call to `run()` starts a fresh simulation: an empty belt, idle workers and an
empty sink. Any iterator can be used as the source, e.g. a generator function that
yields a fixed sequence of parts.

## Running tests

```bash
python3 -m unittest discover -s tests -t .
```

CI runs the suite on Python 3.10–3.14 for every push to `main` and every pull request.
