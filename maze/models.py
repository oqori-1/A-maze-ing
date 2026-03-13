# from config_parser import MazeConfig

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
        for i in range(self.height):
            rows = []
            for j in range(self.width):
                rows.append(Cell(0,1))
            self.grid.append(rows)
        print(self.grid)

    def is_inside(self,x,y) ->bool:
        pass

    def get_cell(self, x: int, y: int):
        return self.grid[y][x]

    def get_neighbors(self, cell: Cell) -> list:
        neighbors = []
        
        pass

    def remove_wall_between(self, cell_a: Cell, cell_b: Cell) -> None:
        pass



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