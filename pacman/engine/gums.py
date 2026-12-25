from pacman.maze.maze import Maze
from pacman.maze.grid_gen import Grid

class Gums:

	def __init__(self, grid: Maze):
		self.grid = grid
		self.start_cell = self.grid.start_cells()
		self.super_g = self.grid.corners()
		self.gums_set = self._gums_set()

	def _gums_set(self) -> list[tuple[int, int]]:
		gums_places = []
		y = 0
		for row in self.grid.grid:
			for x in range(len(row)):
				if not self.grid.is_blocked(x, y):
					if (x, y) not in self.super_g:
						if (x, y) != self.start_cell:
							gums_places.append((x, y))
			y += 1
		return gums_places

	def eat(self, cordinate: tuple[int, int]) -> None | bool:
		# if None rah bayna
		# if True Super gum
		# if False normal gum
		if cordinate in self.super_g:
			self.super_g.remove(cordinate)
			return True
		if cordinate in self.gums_set:
			self.gums_set.remove(cordinate)
			return False
		return None

	def s_gums_c(self) -> int:
		return len(self.super_g)

	def gums_c(self) -> int:
		return len(self.gums_set)


# imma use a dummy for now and imma organize things on games
# or somewhere else but for now imma just use a dummy
# and some tests madich 3lihom
# if __name__ == "__main__":
# 	grid_dummy = Grid()
# 	grid = Maze(grid_dummy.build_grid())
# 	s = Gums(grid)
# 	print(s.gums_set)
# 	# print(s.start_cell)