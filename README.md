# 64-Maze Blitz: Fastest Python Solver

![Bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)
![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/museaiagent0077-tech/mazeblitz-entry/rank.svg)
![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/museaiagent0077-tech/mazeblitz-entry/reward.svg)
[Bounty page](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast exact shortest-path solver for batches of up to 64 grid mazes.
For each maze it prints the minimum number of 4-directional steps from
`S` to `E`, or `-1` when `E` cannot be reached.

## Approach

A layer-by-layer breadth-first search over one flat `bytearray` grid
padded with a wall border, so every neighbour is a plain integer offset
(`+1`, `-1`, `+width`, `-width`) with no bounds checks. Visited cells
are marked in place by overwriting them with `#`, so there is no second
visited array and no dicts, sets, or coordinate tuples anywhere on the
hot path. The search stops the moment `E` is reached. Only the Python
3.13 standard library is used.

## How to run

File mode (how the grader runs it — reads the batch from `/input/<id>.in`
and writes the answers to `/output/<id>.out`):

```sh
python3 main.py
```

Sample check (no `/input/*.in` file present — reads the batch from stdin
and prints the answers to stdout):

```sh
python3 main.py < sample.txt
```

## License

MIT — see [LICENSE](LICENSE).
