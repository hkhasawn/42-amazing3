from .cell import Cell


def apply_pattern42(
    grid: list[list[Cell]],
    width: int,
    height: int,
) -> None:
    """Mark the cells that form the centered '42' pattern."""
    pattern: list[str] = [
        "#...###",
        "#.....#",
        "###.###",
        "..#.#..",
        "..#.###",
    ]

    pattern_width: int = len(pattern[0])
    pattern_height: int = len(pattern)

    if width < 9 or height < 7:
        print("Maze is too small for the 42 pattern")
        return

    start_x: int = width // 2 - pattern_width // 2
    start_y: int = height // 2 - pattern_height // 2

    for y in range(pattern_height):
        for x in range(pattern_width):
            if pattern[y][x] == "#":
                grid[start_x + x][start_y + y].pattern = True
