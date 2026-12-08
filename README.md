*This activity has been created as part of the 42 curriculum by kkharfan and hkhasawn.*

# A-Maze-ing

## Description

**A-Maze-ing** is a Python maze-generation project developed as part of the 42 curriculum.

The program reads a configuration file, generates a valid maze, displays it in the terminal, calculates a shortest path from the entry to the exit, and writes the maze to an output file using hexadecimal wall encoding.

The project supports two maze-generation modes:

- `PERFECT=True`: generates a perfect maze with no loops.
- `PERFECT=False`: generates a playable Pac-Man-like board with multiple independent routes and very few dead ends.

The project also supports:

- Reproducible random generation using a seed.
- Configurable maze dimensions.
- Configurable entry and exit coordinates.
- A centered visible `42` pattern made from fully closed cells when the maze is large enough.
- Shortest-path calculation using BFS.
- Terminal visualization.
- Show/Hide shortest path.
- Maze regeneration.
- Wall-color changes.
- A reusable `mazegen` Python package.

## Instructions

### Requirements

The project requires:

- Python 3.10 or later
- `flake8`
- `mypy`

A virtual environment is recommended.

### Install development dependencies

```bash
make install
```

### Run the project

```bash
python3 a_maze_ing.py config.txt
```

or:

```bash
make run
```

A different configuration filename may also be used:

```bash
python3 a_maze_ing.py my_config.txt
```

### Debug

```bash
make debug
```

### Lint and type checking

```bash
make lint
```

This runs:

```bash
flake8 .
mypy . --warn-return-any --warn-unused-ignores \
       --ignore-missing-imports \
       --disallow-untyped-defs \
       --check-untyped-defs
```

An optional strict check is available:

```bash
make lint-strict
```

### Clean temporary files

```bash
make clean
```

## Configuration File

The configuration file uses one `KEY=VALUE` pair per line.

Lines beginning with `#` are ignored as comments.

The parser accepts configuration keys regardless of letter case.

For example:

```text
WIDTH=20
width=20
WiDtH=20
```

are interpreted as the same key.

### Required keys

| Key | Description | Example |
|---|---|---|
| `WIDTH` | Maze width in cells | `WIDTH=20` |
| `HEIGHT` | Maze height in cells | `HEIGHT=15` |
| `ENTRY` | Entry coordinates `(x,y)` | `ENTRY=0,0` |
| `EXIT` | Exit coordinates `(x,y)` | `EXIT=19,14` |
| `OUTPUT_FILE` | Output filename | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | Maze generation mode | `PERFECT=True` |

### Optional keys

| Key | Description | Example |
|---|---|---|
| `SEED` | Seed used for reproducible random generation | `SEED=42` |

### Example configuration

```text
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=False
SEED=42
```

The parser validates:

- Missing required keys.
- Invalid numeric values.
- Invalid coordinate format.
- Entry or exit outside the maze.
- Entry equal to exit.
- Invalid boolean values.
- Impossible maze dimensions for playable mode.
- Unknown configuration keys.

Invalid configuration values are reported with a clear error message.

## Maze Representation

The maze is stored as:

```python
grid[x][y]
```

where:

- `x` represents the column.
- `y` represents the row.

Each element is a `Cell`.

A cell stores four walls:

```text
north
east
south
west
```

Each wall is represented by a boolean value:

```text
True  -> wall closed
False -> wall open
```

Cells also contain:

```text
visited
pattern
x
y
```

The `pattern` attribute identifies cells belonging to the `42` pattern.

## Maze Generation Algorithm

The project uses **iterative Depth-First Search with backtracking** to generate the base maze.

The implementation uses an explicit stack instead of recursion.

### Algorithm

1. Start from the entry cell.
2. Mark the current cell as visited.
3. Find valid unvisited neighboring cells.
4. Choose one neighbor randomly.
5. Remove the wall between the current cell and that neighbor.
6. Mark the neighbor as visited.
7. Push the neighbor onto the stack.
8. If there are no available neighbors, pop from the stack.
9. Continue until the stack is empty.

The `42` pattern cells are excluded from normal maze generation.

### Why DFS with backtracking?

This algorithm was chosen because:

- It is simple to understand and implement.
- It naturally creates a connected maze.
- It produces a spanning-tree structure for perfect mazes.
- It works well with a grid representation.
- It integrates easily with the `42` pattern.
- It supports deterministic generation when a seed is used.

## Perfect Mode

When:

```text
PERFECT=True
```

the maze is generated as a perfect maze.

This means:

- All corridor cells are reachable.
- There are no loops.
- There is exactly one path between any two reachable corridor cells.
- The shortest path from entry to exit is unique.

## Playable Mode

When:

```text
PERFECT=False
```

the project first generates a perfect maze and then opens additional walls to reduce dead ends and create loops.

The resulting board aims to satisfy the Pac-Man-like requirements:

- All corridor cells are reachable.
- The four corners are reachable.
- The centre is reachable.
- There are at least two independent routes.
- Dead ends remain rare.
- Wall coherence is preserved.

## The 42 Pattern

The project contains a visible `42` pattern made from fully closed cells.

The pattern is represented internally as:

```text
#...###
#.....#
###.###
..#.#..
..#.###
```

Each `#` represents a cell where:

```python
cell.pattern = True
```

and all four walls remain closed.

The pattern is placed near the centre of the maze.

If the maze is too small to safely contain the pattern, it is omitted and the program prints:

```text
Maze is too small for the 42 pattern
```

The entry and exit are not allowed to be placed inside a `42` pattern cell.

## Shortest Path

The shortest path is calculated using **Breadth-First Search (BFS)**.

The BFS starts at the configured entry and explores accessible neighboring cells through open walls.

Cells belonging to the `42` pattern are ignored.

The returned path is a string containing only:

```text
N E S W
```

The shortest path is:

- Written to the output file.
- Used in the terminal visualization.
- Available through the reusable maze generator.

## Output File Format

The generated maze is written row by row.

Each cell is represented by one hexadecimal digit.

The wall bits are:

| Bit | Direction |
|---|---|
| `0` | North |
| `1` | East |
| `2` | South |
| `3` | West |

A closed wall sets its bit to `1`.

After the maze grid, the file contains an empty line followed by:

1. Entry coordinates.
2. Exit coordinates.
3. The shortest path using `N`, `E`, `S`, and `W`.

## Terminal Controls

While the maze is displayed:

```text
P - Show/Hide path
R - Regenerate maze
C - Change wall color
Q - Quit
```

The `42` pattern remains visible as fully closed cells.

## Reusable Maze Generator

The reusable package is `mazegen`.

### Basic example

```python
from mazegen.generator import MazeGenerator

generator = MazeGenerator(
    width=20,
    height=15,
    entry=(0, 0),
    exit=(19, 14),
    perfect=True,
    seed=42,
)

generator.generate()

grid = generator.grid
solution = generator.find_shortest_path()

print(solution)
```

### Custom parameters

The constructor accepts:

```text
width
height
entry
exit
perfect
seed
```

For example:

```python
generator = MazeGenerator(
    width=30,
    height=20,
    entry=(0, 0),
    exit=(29, 19),
    perfect=False,
    seed=123,
)
```

### Accessing generated data

After:

```python
generator.generate()
```

the generated maze structure is available through:

```python
generator.grid
```

The shortest path is available through:

```python
generator.find_shortest_path()
```

## Building the Reusable Package

Build tools can be installed with:

```bash
python3 -m pip install build
```

Then build the package with:

```bash
python3 -m build
```

This generates package files such as:

```text
dist/mazegen-1.0.0-py3-none-any.whl
dist/mazegen-1.0.0.tar.gz
```

The wheel can be installed with:

```bash
python3 -m pip install dist/mazegen-1.0.0-py3-none-any.whl
```

## Project Structure

```text
a-maze-ing/
├── a_maze_ing.py
├── config.txt
├── config_parser.py
├── maze_writer.py
├── Makefile
├── pyproject.toml
├── README.md
├── LICENSE.md
├── .gitignore
├── display/
│   ├── __init__.py
│   └── ascii_display.py
└── mazegen/
    ├── __init__.py
    ├── cell.py
    ├── generator.py
    └── pattern42.py
```

## Team and Project Management

### Team members

- `kkharfan`
- `hkhasawn`

### Roles

Update this section with the real division of work before submission.

Example format:

```text
kkharfan:
- Configuration parsing
- Testing
- Documentation

hkhasawn:
- Maze generation
- 42 pattern
- Terminal display
- Packaging
```

### Planning

The project was developed incrementally:

1. Parse and validate the configuration file.
2. Build the `Cell` and grid representation.
3. Implement perfect maze generation using iterative DFS with backtracking.
4. Implement the centered `42` pattern.
5. Add non-perfect playable maze generation.
6. Implement shortest-path search using BFS.
7. Add hexadecimal output.
8. Add terminal display and interactions.
9. Add linting, type checking, packaging, and edge-case testing.

The plan evolved as edge cases were discovered, especially around the `42` pattern, small maze sizes, entry/exit positions, seed reproducibility, and playable-mode requirements.

### What worked well

- Iterative DFS produced valid perfect mazes reliably.
- BFS provided a simple shortest-path implementation.
- The `Cell` structure kept wall handling clear.
- Using `grid[x][y]` kept coordinates consistent.
- The provided maze analyzer was useful for verifying wall coherence, connectivity, loops, and dead ends.
- Seed-based generation made testing reproducible.

### What could be improved

- More automated unit tests could be added.
- Additional generation algorithms could be supported.
- The terminal interface could be extended with more display options.
- Error messages could be made even more specific for additional edge cases.

### Tools used

- Python 3
- `flake8`
- `mypy`
- `pytest` / test scripts where applicable
- `maze_analyzer.py`
- `pip`
- Python build tools
- Git

## Resources

Useful references include:

- Python documentation: https://docs.python.org/3/
- Python `random` module documentation.
- Python `collections.deque` documentation.
- PEP 8.
- PEP 257.
- mypy documentation.
- flake8 documentation.
- Python Packaging User Guide.
- General references on Depth-First Search, Breadth-First Search, spanning trees, and maze generation.

### AI usage

AI tools were used to assist with:

- Reviewing project requirements.
- Explaining maze-generation concepts.
- Reviewing edge cases.
- Suggesting testing strategies.
- Helping identify type-checking and linting issues.
- Reviewing documentation wording.

All generated suggestions were reviewed, tested, and adapted to the project before use.

## License

See `LICENSE.md` for the license under which the reusable maze generator may be reused and distributed.
