# 64-Maze Blitz: Fastest Python Solver

Exact shortest-path solver for batches of grid mazes.

## Usage

The program reads the batch from `/input/<id>.in` (the only file in
`/input`) and writes one answer per maze to `/output/<id>.out`.
If `/input` holds no file (local testing only), it falls back to reading
standard input and writing to standard output.

Input format: line 1 is `T` (number of mazes). Each maze starts with a
line `R C`, followed by `R` lines of `C` characters (`.` open, `#` wall,
`S` start, `E` exit, exactly one `S` and one `E` on different cells).
Output: `T` lines, the minimum number of 4-directional steps from `S`
to `E`, or `-1` if unreachable.

## Algorithm

Bidirectional breadth-first search, layer by layer, always expanding
the smaller frontier first. A meeting candidate is recorded whenever
an expansion step reaches a cell already visited by the other search;
the answer is the minimum candidate found. The search stops once the
sum of the two frontier depths exceeds the best candidate, which
provably cannot hide a shorter path; it also stops as soon as the
best candidate equals the Manhattan distance between `S` and `E`,
which no path can beat.

Data structures (chosen for speed, per the reference program's notes):

- flat grid padded with a one-cell wall border, so no bounds checks
  are needed during the search;
- a `bytearray` for walls (1 = wall), built with `bytes.translate`
  at C speed;
- plain `int` lists for the two distance arrays;
- list frontiers with index pointers (no `deque`, no `dict`/`set`).

Only `sys` and `os` are imported. Python 3.13 standard library only,
no network.

## Correctness

Verified against all three public examples (`ex1-brief`, `ex2-edges`,
`p1-practice`) and cross-checked against an independent plain BFS on
hundreds of randomized mazes (open, dense-wall, corridor, spiral,
pocket and edge shapes, including 2x2, 2x120, 120x2 and 120x120):
zero mismatches.
