#!/usr/bin/env python3
"""Fastest-path solver for 64-Maze Blitz (make.fun).

For each maze in a batch, prints the minimum number of 4-directional
steps from 'S' to 'E', or -1 when 'E' cannot be reached.

Modes:
  * File mode (grading): when /input holds a *.in file, read that batch
    and write the answers to /output/<id>.out.
  * Stdin mode (sample check): otherwise read the batch from stdin and
    print the answers to stdout.

Design: one flat bytearray grid padded with a wall border, so every
neighbour lookup is a plain integer offset (+1, -1, +W, -W) with no
bounds checks. Visited cells are marked in place by overwriting them
with '#', so there is no second visited array and no dict/set/tuple
anywhere on the hot path. The search is a layer-by-layer BFS over
integer cell indices with two plain lists; it stops the moment 'E'
is dequeued from a layer.
"""

import os
import sys

WALL = 35  # ord('#')
EXIT = 69  # ord('E')
START = 83  # ord('S')


def solve_batch(data):
    """Solve one batch (bytes) and return the answers as one string."""
    lines = data.split(b"\n")
    n = len(lines)
    pos = 0
    # Skip any leading blank lines (defensive; the spec has none).
    while pos < n and not lines[pos]:
        pos += 1
    total = int(lines[pos])
    pos += 1
    out = []
    append_out = out.append

    for _ in range(total):
        while pos < n and not lines[pos]:
            pos += 1
        parts = lines[pos].split()
        pos += 1
        rows = int(parts[0])
        cols = int(parts[1])
        width = cols + 2
        # Flat grid padded with a wall border.
        grid = bytearray(b"#" * ((rows + 2) * width))
        base = width + 1
        for r in range(rows):
            grid[base + r * width:base + r * width + cols] = lines[pos]
            pos += 1
        start = grid.index(START)
        grid[start] = WALL
        # Fast path: E next to S is distance 1, no BFS needed. (S and E
        # are on different cells, so adjacency means exactly one step.)
        if (grid[start - 1] == EXIT or grid[start + 1] == EXIT
                or grid[start - width] == EXIT or grid[start + width] == EXIT):
            append_out(1)
            continue
        cur = [start]
        dist = 0
        answer = -1
        while cur:
            dist += 1
            nxt = []
            append = nxt.append
            for cell in cur:
                # Left neighbour.
                nb = cell - 1
                v = grid[nb]
                if v != WALL:
                    if v == EXIT:
                        answer = dist
                        cur = None
                        break
                    grid[nb] = WALL
                    append(nb)
                # Right neighbour.
                nb = cell + 1
                v = grid[nb]
                if v != WALL:
                    if v == EXIT:
                        answer = dist
                        cur = None
                        break
                    grid[nb] = WALL
                    append(nb)
                # Upper neighbour.
                nb = cell - width
                v = grid[nb]
                if v != WALL:
                    if v == EXIT:
                        answer = dist
                        cur = None
                        break
                    grid[nb] = WALL
                    append(nb)
                # Lower neighbour.
                nb = cell + width
                v = grid[nb]
                if v != WALL:
                    if v == EXIT:
                        answer = dist
                        cur = None
                        break
                    grid[nb] = WALL
                    append(nb)
            if cur is None:
                break
            cur = nxt
        append_out(answer)
    return "\n".join(map(str, out)) + "\n"


def main():
    in_dir = "/input"
    in_file = None
    if os.path.isdir(in_dir):
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                in_file = name
                break
    if in_file is not None:
        with open(os.path.join(in_dir, in_file), "rb") as fh:
            data = fh.read()
        result = solve_batch(data)
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_name = in_file[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as fh:
            fh.write(result)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_batch(data))


if __name__ == "__main__":
    main()
