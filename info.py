class Cell:
    def __init__(self) -> None:
        self.x = None
        self.y = None
        self.north = True
        self.east = True
        self.south = True
        self.west = True
        self.visited = False


class Maze:
    def __init__(self) -> None:
        self.width = None
        self.height = None
        self.entry = None
        self.exit = None
        self.grid = list[list[Cell]]



class MazeGenerator:
    def __init__(self) -> None:
        self.maze = None