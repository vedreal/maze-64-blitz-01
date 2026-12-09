# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/vedreal/maze-64-blitz-01/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/vedreal/maze-64-blitz-01/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on make.fun: a fast, exact shortest-path solver for batches of grid mazes, written in pure Python 3 standard library.

## What it does

`main.py` reads a batch of mazes from `/input/<id>.in` and writes one line
per maze to `/output/<id>.out`: the minimum number of 4-directional steps
from `S` to `E`, or `-1` if the exit is unreachable. When no `/input` file
is present it reads standard input and writes standard output instead (the
listing's sample check). Input format: line 1 is `T` (1..64); each maze is
`R C` followed by `R` lines of `C` characters (`.`, `#`, `S`, `E`).

## How it works

Bidirectional breadth-first search over a flat grid padded with walls, so
a step outside the maze is a wall by construction (no edge wrapping, no
rows running together). One bytearray marks every cell (0 open/unvisited,
1 reached from the start, 2 reached from the exit, 3 wall, built from the
grid with one C-speed `bytes.translate`), and one integer list holds the
distances the two searches need when they meet. Each layer expands the
smaller frontier. A meeting gives a candidate answer, and the search stops
as soon as the candidate can no longer be beaten: any path not yet found
must cross from the forward-visited region to a cell outside it, costing
at least forward depth + backward depth + 2, so once
`best <= forward depth + backward depth + 1`, best is the shortest path.
If a frontier runs dry with no meeting, the answer is `-1`.

## Verification

- All 3 public examples from the kit match their reference outputs
  (`ex1-brief`, `ex2-edges`, `p1-practice`).
- Fuzzed against a simple deque reference BFS: 2039 random mazes (open,
  random-wall, dense near-percolation, serpentine corridors, 2x2, 2x120,
  120x2, S/E boxed in a walled pocket), 0 mismatches.
- Practice test (`p1-practice`, ~212,000 cells): ~17 ms solve time,
  ~0.048 s wall including interpreter startup, far inside the 0.75 s cap.
- Synthetic worst cases (250,000-cell batches): 1.1x to 2.4x faster than a
  plain single-direction BFS on the heavy shapes (open 120x120 grids,
  serpentine corridors, random 60x60 grids).

## License

MIT. See [LICENSE](LICENSE).
