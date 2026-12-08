from mazegen.cell import Cell

RESET: str = "\033[0m"

WALL_COLORS: dict[str, str] = {
    "white": "\033[97m",
    "red": "\033[91m",
    "green": "\033[92m",
    "blue": "\033[94m",
    "yellow": "\033[93m",
    "cyan": "\033[96m",
}


def display_maze(
    grid: list[list[Cell]],
    width: int,
    height: int,
    entry: tuple[int, int],
    exit_pos: tuple[int, int],
    path: str,
    show_path: bool = True,
    wall_color: str = "white",
) -> None:
    """Display the maze in the terminal."""
    path_cells: set[tuple[int, int]] = set()

    if show_path:
        x, y = entry
        path_cells.add((x, y))

        for direction in path:
            if direction == "N":
                y -= 1
            elif direction == "E":
                x += 1
            elif direction == "S":
                y += 1
            elif direction == "W":
                x -= 1

            path_cells.add((x, y))

    color: str = WALL_COLORS.get(
        wall_color,
        WALL_COLORS["white"],
    )

    print(color + "+" + "---+" * width + RESET)

    for y in range(height):
        row: str = color + "|" + RESET
        bottom: str = color + "+" + RESET

        for x in range(width):
            cell: Cell = grid[x][y]

            if (x, y) == entry:
                content = " E "
            elif (x, y) == exit_pos:
                content = " X "
            elif cell.pattern:
                content = "###"
            elif (x, y) in path_cells:
                content = " * "
            else:
                content = "   "

            row += content

            if cell.east:
                row += color + "|" + RESET
            else:
                row += " "

            if cell.south:
                bottom += color + "---+" + RESET
            else:
                bottom += "   " + color + "+" + RESET

        print(row)
        print(bottom)
