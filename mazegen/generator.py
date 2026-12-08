import random
from collections import deque

from .cell import Cell
from .pattern42 import apply_pattern42


class MazeGenerator:
    """Generate and manage a maze."""

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        perfect: bool,
        seed: int | None,
    ) -> None:
        """Initialize the maze generator."""
        self.width: int = width
        self.height: int = height
        self.entry: tuple[int, int] = entry
        self.exit: tuple[int, int] = exit
        self.perfect: bool = perfect
        self.seed: int | None = seed
        self.random: random.Random = random.Random(seed)

        self.grid: list[list[Cell]] = []

        for x in range(width):
            column: list[Cell] = []

            for y in range(height):
                column.append(Cell(x, y))

            self.grid.append(column)

        apply_pattern42(
            self.grid,
            self.width,
            self.height,
        )
        entry_cell = self.grid[self.entry[0]][self.entry[1]]
        exit_cell = self.grid[self.exit[0]][self.exit[1]]

        if entry_cell.pattern:
            raise ValueError("ENTRY cannot be inside the 42 pattern")

        if exit_cell.pattern:
            raise ValueError("EXIT cannot be inside the 42 pattern")

    def get_neighbors(self, x: int, y: int) -> list[Cell]:
        """Return neighboring cells."""
        neighbors: list[Cell] = []

        if y - 1 >= 0:
            neighbors.append(self.grid[x][y - 1])

        if x + 1 < self.width:
            neighbors.append(self.grid[x + 1][y])

        if y + 1 < self.height:
            neighbors.append(self.grid[x][y + 1])

        if x - 1 >= 0:
            neighbors.append(self.grid[x - 1][y])

        return neighbors

    def get_unvisited_neighbors(
        self,
        x: int,
        y: int,
    ) -> list[Cell]:
        """Return unvisited neighboring cells."""
        neighbors: list[Cell] = []

        if y - 1 >= 0:
            cell = self.grid[x][y - 1]

            if not cell.visited and not cell.pattern:
                neighbors.append(cell)

        if x + 1 < self.width:
            cell = self.grid[x + 1][y]

            if not cell.visited and not cell.pattern:
                neighbors.append(cell)

        if y + 1 < self.height:
            cell = self.grid[x][y + 1]

            if not cell.visited and not cell.pattern:
                neighbors.append(cell)

        if x - 1 >= 0:
            cell = self.grid[x - 1][y]

            if not cell.visited and not cell.pattern:
                neighbors.append(cell)

        return neighbors

    def get_random_unvisited_neighbor(
        self,
        x: int,
        y: int,
    ) -> Cell | None:
        """Return a random unvisited neighbor."""
        unvisit: list[Cell] = self.get_unvisited_neighbors(x, y)

        if not unvisit:
            return None

        ran: int = self.random.randint(
            0,
            len(unvisit) - 1,
        )

        return unvisit[ran]

    def remove_wall(
        self,
        current: Cell,
        neighbor: Cell,
    ) -> None:
        """Remove the wall between two cells."""
        if current.x == neighbor.x and current.y - 1 == neighbor.y:
            current.north = False
            neighbor.south = False

        elif current.x + 1 == neighbor.x and current.y == neighbor.y:
            current.east = False
            neighbor.west = False

        elif current.x == neighbor.x and current.y + 1 == neighbor.y:
            current.south = False
            neighbor.north = False

        elif current.x - 1 == neighbor.x and current.y == neighbor.y:
            current.west = False
            neighbor.east = False

    def generate(self) -> None:
        """Generate the maze."""
        if self.perfect:
            self.generate_perfect()
        else:
            self.generate_non_perfect()

    def generate_perfect(self) -> None:
        """Generate a perfect maze using DFS."""
        stack: list[Cell] = []

        current: Cell = self.grid[self.entry[0]][self.entry[1]]

        current.visited = True
        stack.append(current)

        while stack:
            current = stack[-1]

            neighbor = self.get_random_unvisited_neighbor(
                current.x,
                current.y,
            )

            if neighbor:
                self.remove_wall(
                    current,
                    neighbor,
                )

                neighbor.visited = True
                stack.append(neighbor)

            else:
                stack.pop()

    def generate_non_perfect(self) -> None:
        """Generate a maze with additional paths."""

        def get_dead_ends() -> list[Cell]:
            """Return dead-end cells."""
            dead_ends: list[Cell] = []

            for x in range(self.width):
                for y in range(self.height):
                    current: Cell = self.grid[x][y]

                    if current.pattern:
                        continue

                    open_paths: int = 0

                    if not current.north:
                        open_paths += 1

                    if not current.east:
                        open_paths += 1

                    if not current.south:
                        open_paths += 1

                    if not current.west:
                        open_paths += 1

                    if open_paths == 1:
                        dead_ends.append(current)

            return dead_ends

        def has_wall_between(
            current: Cell,
            neighbor: Cell,
        ) -> bool:
            """Check if two cells have a wall between them."""
            if current.x + 1 == neighbor.x and current.y == neighbor.y:
                return current.east

            if current.x - 1 == neighbor.x and current.y == neighbor.y:
                return current.west

            if current.x == neighbor.x and current.y - 1 == neighbor.y:
                return current.north

            if current.x == neighbor.x and current.y + 1 == neighbor.y:
                return current.south

            return False

        self.generate_perfect()

        dead_ends: list[Cell] = get_dead_ends()

        for current in dead_ends:
            neighbors: list[Cell] = self.get_neighbors(
                current.x,
                current.y,
            )

            self.random.shuffle(neighbors)

            for neighbor in neighbors:
                if neighbor.pattern:
                    continue

                if has_wall_between(
                    current,
                    neighbor,
                ):
                    self.remove_wall(
                        current,
                        neighbor,
                    )
                    break

    def get_direction(
        self,
        current: Cell,
        neighbor: Cell,
    ) -> str:
        """Return the direction from one cell to another."""
        if current.x + 1 == neighbor.x and current.y == neighbor.y:
            return "E"

        if current.x - 1 == neighbor.x and current.y == neighbor.y:
            return "W"

        if current.x == neighbor.x and current.y - 1 == neighbor.y:
            return "N"

        if current.x == neighbor.x and current.y + 1 == neighbor.y:
            return "S"

        raise ValueError("Cells are not neighbors")

    def find_shortest_path(self) -> str:
        """Return the shortest path from entry to exit."""
        queue: deque[tuple[tuple[int, int], str]] = deque()

        visited: set[tuple[int, int]] = set()

        queue.append((self.entry, ""))
        visited.add(self.entry)

        while queue:
            current, path = queue.popleft()

            if current == self.exit:
                return path

            current_cell: Cell = self.grid[current[0]][current[1]]

            neighbors: list[Cell] = self.get_neighbors(
                current_cell.x,
                current_cell.y,
            )

            for neighbor in neighbors:
                if neighbor.pattern:
                    continue

                neighbor_pos: tuple[int, int] = (
                    neighbor.x,
                    neighbor.y,
                )

                if neighbor_pos in visited:
                    continue

                direction: str = self.get_direction(
                    current_cell,
                    neighbor,
                )

                if direction == "N" and current_cell.north:
                    continue

                if direction == "E" and current_cell.east:
                    continue

                if direction == "S" and current_cell.south:
                    continue

                if direction == "W" and current_cell.west:
                    continue

                visited.add(neighbor_pos)

                queue.append(
                    (
                        neighbor_pos,
                        path + direction,
                    )
                )

        raise ValueError("No path from ENTRY to EXIT")
