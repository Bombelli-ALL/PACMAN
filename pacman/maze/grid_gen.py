from ready_maze.mazegenerator import MazeGenerator
from pacman.config.config import Loader

class Grid:

	def __init__(self, config_path: str = "config.json", 
	             lvl: int = 0):
		self.conf: Loader = Loader(config_path)
		self.lvl: int = lvl

	def build_grid(self) -> list[list[int]]:
		grid = MazeGenerator((self.conf.conf.level[self.lvl].width,
		                     self.conf.conf.level[self.lvl].height),
							 seed=42,
							 perfect=False)
		return grid.maze


#labgiti test alaa selection mn if tal lakher o warek 3la ctrl + / 
#hhhhhhhhhhhhhhhhhhhhhh 3ich
# if __name__ == "__main__":
#     for lvl in range(4):
#         grid = Grid(lvl=lvl).build_grid()
#         print(f"lvl {lvl}: {len(grid[0])} wide, {len(grid)} tall")

#     for row in Grid(lvl=0).build_grid():
#         print(" ".join(f"{c:X}" for c in row))