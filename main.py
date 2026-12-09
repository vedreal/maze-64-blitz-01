#!/usr/bin/env python3
"""64-Maze Blitz: fast exact shortest-path solver for batches of grid mazes.

Reads a batch of mazes from /input/<id>.in and writes one line per maze to
/output/<id>.out: the minimum number of 4-directional steps from 'S' to
'E', or -1 if unreachable. When no /input file is present it reads standard
input and writes standard output instead (the listing's sample check).

Method: bidirectional breadth-first search over a flat grid padded with
walls. The grid is one bytes object, so a neighbour outside the maze is a
wall by construction (no edge wrapping, no row run-together). One bytearray
marks every cell (0 open and unvisited, 1 reached from the start, 2 reached
from the exit, 3 wall, built from the grid with one C-speed translate), and
one integer list holds the distances the two searches need when they meet:
a positive value is a forward distance + 1, a negative value a backward
distance + 1. Each layer expands the smaller frontier. A meeting of the
two searches gives a candidate answer; the search stops as soon as the
candidate can no longer be beaten, which is provably the shortest path:
any path not yet found must cross from the forward-visited region to a
cell outside it, and such a crossing costs at least (forward depth +
backward depth + 2), so once best <= forward depth + backward depth + 1,
best is optimal. If a frontier runs dry with no meeting, the exit is
unreachable.
"""

import os
import sys

WALL = 35  # ord('#')
_MARK_TABLE = bytes([3 if i == WALL else 0 for i in range(256)])


def solve_maze(grid, width, start, goal):
    """Shortest 4-directional path length from start to goal, or -1."""
    mark = bytearray(grid.translate(_MARK_TABLE))
    dist = [0] * len(grid)
    mark[start] = 1
    dist[start] = 1
    mark[goal] = 2
    dist[goal] = -1
    fwd = [start]
    bwd = [goal]
    df = 0
    db = 0
    best = 1 << 30
    w = width
    while fwd and bwd:
        if len(fwd) <= len(bwd):
            df += 1
            nd = df + 1
            nxt = []
            ap = nxt.append
            for u in fwd:
                v = u - 1
                m = mark[v]
                if m == 0:
                    mark[v] = 1
                    dist[v] = nd
                    ap(v)
                elif m == 2:
                    c = df - dist[v] - 1
                    if c < best:
                        best = c
                v = u + 1
                m = mark[v]
                if m == 0:
                    mark[v] = 1
                    dist[v] = nd
                    ap(v)
                elif m == 2:
                    c = df - dist[v] - 1
                    if c < best:
                        best = c
                v = u - w
                m = mark[v]
                if m == 0:
                    mark[v] = 1
                    dist[v] = nd
                    ap(v)
                elif m == 2:
                    c = df - dist[v] - 1
                    if c < best:
                        best = c
                v = u + w
                m = mark[v]
                if m == 0:
                    mark[v] = 1
                    dist[v] = nd
                    ap(v)
                elif m == 2:
                    c = df - dist[v] - 1
                    if c < best:
                        best = c
            fwd = nxt
            if best <= df + db + 1:
                return best
        else:
            db += 1
            nd = -(db + 1)
            nxt = []
            ap = nxt.append
            for u in bwd:
                v = u - 1
                m = mark[v]
                if m == 0:
                    mark[v] = 2
                    dist[v] = nd
                    ap(v)
                elif m == 1:
                    c = db + dist[v] - 1
                    if c < best:
                        best = c
                v = u + 1
                m = mark[v]
                if m == 0:
                    mark[v] = 2
                    dist[v] = nd
                    ap(v)
                elif m == 1:
                    c = db + dist[v] - 1
                    if c < best:
                        best = c
                v = u - w
                m = mark[v]
                if m == 0:
                    mark[v] = 2
                    dist[v] = nd
                    ap(v)
                elif m == 1:
                    c = db + dist[v] - 1
                    if c < best:
                        best = c
                v = u + w
                m = mark[v]
                if m == 0:
                    mark[v] = 2
                    dist[v] = nd
                    ap(v)
                elif m == 1:
                    c = db + dist[v] - 1
                    if c < best:
                        best = c
            bwd = nxt
            if best <= df + db + 1:
                return best
    return best if best < (1 << 30) else -1


def solve_batch(data):
    """Solve every maze in one input batch; return the output text."""
    lines = data.split(b"\n")
    total = int(lines[0])
    idx = 1
    out = []
    for _ in range(total):
        sp = lines[idx].find(b" ")
        rows = int(lines[idx][:sp])
        cols = int(lines[idx][sp + 1:])
        idx += 1
        width = cols + 2
        wall = b"#" * width
        # Each padded row is '#' + row + '#'; two '#'s sit between rows
        # (one closes a row, one opens the next), so join rows with '##'.
        grid = wall + b"#" + b"##".join(lines[idx:idx + rows]) + b"#" + wall
        idx += rows
        start = grid.find(b"S")
        goal = grid.find(b"E")
        out.append(str(solve_maze(grid, width, start, goal)))
    return "\n".join(out) + "\n"


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
        ins = [n for n in names if n.endswith(".in")]
        if ins:
            in_path = os.path.join("/input", ins[0])
            out_path = os.path.join(
                "/output", ins[0][:-3] + ".out"
            )
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        text = solve_batch(data)
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(text)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_batch(data))


if __name__ == "__main__":
    main()
