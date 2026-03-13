

class MazeGenerator:
    def __init__(self) -> None:
        self.maze = None
        self.stack = []

    def generate(self):
        pass


# 1. Config parsing
#    config.txt -> MazeConfig

# 2. Maze modeling
#    MazeConfig -> Maze + Cell grid

# 3. Maze generation
#    MazeGenerator -> opens walls and creates real maze

# 4. Maze solving
#    MazeSolver -> shortest path

# 5. Output writing
#    MazeWriter -> hex file

# 6. Rendering
#    MazeRenderer -> terminal display