class Cell:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.north = True
        self.east = True
        self.south = True
        self.west = True
        self.visited = False


class Maze:
    def __init__(self, width: int, height: int, entry: tuple[int, int], exit: tuple[int, int]) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.grid = []

    def create_grid(self) -> None:
        self.grid = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(Cell(x, y))
            self.grid.append(row)

    def get_cell(self, x: int, y: int) -> Cell:
        return self.grid[y][x]

    def is_inside(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def get_neighbors(self, cell: Cell) -> list[Cell]:
        neighbors = []
        x = cell.x
        y = cell.y

        if self.is_inside(x, y - 1):
            neighbors.append(self.get_cell(x, y - 1))  # North

        if self.is_inside(x + 1, y):
            neighbors.append(self.get_cell(x + 1, y))  # East

        if self.is_inside(x, y + 1):
            neighbors.append(self.get_cell(x, y + 1))  # South

        if self.is_inside(x - 1, y):
            neighbors.append(self.get_cell(x - 1, y))  # West

        return neighbors



# def create_grid(self):


# MazeConfig
#    ↓
# Maze(width, height, entry, exit)
#    ↓
# Maze creates grid
#    ↓
# grid contains Cell objects
#    ↓
# Maze ready for generation 


# grid[0][0]  grid[0][1]  grid[0][2]  grid[0][3]
# grid[1][0]  grid[1][1]  grid[1][2]  grid[1][3]
# grid[2][0]  grid[2][1]  grid[2][2]  grid[2][3]

# conf = MazeConfig("../config_default.txt")
# conf.load()

# maze = Maze(conf.width, conf.height, conf.entry, conf.exit)

# maze.create_grid()