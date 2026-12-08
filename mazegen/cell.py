class Cell:
    """Represent one cell in the maze."""

    def __init__(self, x: int, y: int) -> None:
        self.east: bool = True
        self.west: bool = True
        self.south: bool = True
        self.north: bool = True
        self.visited: bool = False
        self.x: int = x
        self.y: int = y
        self.pattern: bool = False
