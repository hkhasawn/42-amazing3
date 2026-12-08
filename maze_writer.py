from mazegen.cell import Cell


def cell_to_hex(cell: Cell) -> str:
    """Convert one maze cell walls to a hexadecimal digit."""
    val: int = 0

    if cell.north:
        val += 1
    if cell.east:
        val += 2
    if cell.south:
        val += 4
    if cell.west:
        val += 8

    return format(val, "X")


def grid_to_hex(
    grid: list[list[Cell]],
    width: int,
    height: int,
) -> str:
    """Convert the maze grid to hexadecimal wall representation."""
    result: str = ""

    for y in range(height):
        for x in range(width):
            result += cell_to_hex(grid[x][y])

        result += "\n"

    return result


def write_maze(
    maze_text: str,
    filename: str,
    entry: tuple[int, int],
    exit: tuple[int, int],
    path: str,
) -> None:
    """Write the maze data and shortest path to the output file."""
    with open(filename, "w") as file:
        file.write(maze_text)
        file.write("\n")
        file.write(f"{entry[0]},{entry[1]}\n")
        file.write(f"{exit[0]},{exit[1]}\n")
        file.write(path + "\n")
