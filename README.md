# Exercise: ground vs obstacle

## The scenario

A forward-facing LiDAR is mounted 2.4 m up on the front of a tractor. It scans a
single vertical line ahead of the machine. Each frame is one scan: a set of beams
at known elevations, each reporting a range and an intensity.

The machine is working unattended in a paddock at up to about 12 km/h. It must
come to a stop if there is an obstacle within 15 m of the front of the machine.

`ground_check.py` is a first cut at the detector. It was written quickly, it
works, and it has been demonstrated on flat ground in the yard.

There are seven frames in `frames/`. We won't tell you what's in them.

## What we'd like you to do

**Part 1 — read it and run it, unaided.** Run the detector over all seven
frames. Tell us what you think is happening in each one, where you think the
detector is right, and where you think it's wrong. Tell us what you'd say if this
arrived as a PR.

**Part 2 — tell us what you'd fix first.** And why that, before the others.

**Part 3 — fix it.** For this part, use any tooling you like, AI assistants very
much included.

Talk us through your thinking as you go. We care much more about how you reason
about the data than about how many frames you get right.

## Ground rules

**Parts 1 and 2 are without AI assistance.** Please close or disable any AI
assistant, including inline editor completions, before we start. We want your
read of the data, not a tool's.

**Everything else is fair game throughout** — plot it, print it, dump it into a
spreadsheet, write scratch scripts, use a debugger. If you'd normally reach for
it, reach for it. Visualising the data is a very reasonable first move.

**For Part 3, AI assistants are open and encouraged.**

- Ask us anything about the machine, the sensor, or the operating environment.
  If something is genuinely ambiguous or underspecified, say so — that's a
  legitimate answer, not a cop-out.
- If you think a frame is unclassifiable from the data provided, say that too.

## Running it

```
python3 ground_check.py frames/frame_01.csv
python3 ground_check.py frames/*.csv
```

Python 3, standard library only. No packages required. If you want numpy,
matplotlib or pandas for your own exploration, use them.

## Data format

Each frame is a CSV with a short comment header and three columns:

| column | meaning |
|---|---|
| `elevation_deg` | beam elevation. **Negative is below horizontal.** |
| `range_m` | measured range along the beam. `0.0` means no return. |
| `intensity` | return intensity, 0–255. Higher is a stronger return. |

Beams are spaced 1° apart. Range noise is on the order of a couple of
centimetres.

## System context, if useful

- The detector runs on a Linux edge computer on the machine.
- Frames arrive at about 10 Hz.
- A stop is not free: the machine decelerates hard, the operator is alerted, and
  if it happens repeatedly the customer stops using the product. A missed
  obstacle is obviously worse.
- Assume the machine has an IMU available, whether or not this code uses it.
