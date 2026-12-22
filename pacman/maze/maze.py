class Maze:

	def __init__(self, grid: list[list[int]]):
		self.grid = grid
		try:
			self.width = len(grid[0])
			self.height = len(grid)
		except BaseException:
			print("khassna chi message nadi")
			exit(1)

	def is_blocked(self, x: int, y: int) -> bool:
		"""
		if yes then it's blocked
		"""
		return ((self.grid[y][x]) >= 15)

	def move_check(self, position: tuple[int, int] ,
	               move: str) -> bool:
		# W or w to go up -> Nordt -> 1
		# D or d to go right -> East -> 2
		# S or s to go down -> South -> 4
		# A or a to go left -> West -> 8
		move = move.upper()
		if not self.is_blocked(position[0], position[1]):
			if move == "W":
				return (self.grid[position[1]][position[0]] & 1) == 0
			if move == "D":
				return (self.grid[position[1]][position[0]] & 2) == 0
			if move == "S":
				return (self.grid[position[1]][position[0]] & 4) == 0
			if move == "A":
				return (self.grid[position[1]][position[0]] & 8) == 0
			#ila kant 0 rah possible tmovi
		return False

	def neighbors(self, position: tuple[int, int]) -> list[tuple[int, int]]:
		cell_neighbors = []
		for direction in ["w", "d", "s", "a"]:
			if self.move_check(position, direction):
				if direction == "w":
					cell_neighbors.append((position[0], position[1] - 1))
				if direction == "d":
					cell_neighbors.append((position[0] + 1, position[1]))
				if direction == "s":
					cell_neighbors.append((position[0], position[1] + 1))
				if direction == "a":
					cell_neighbors.append((position[0] - 1, position[1]))
		return cell_neighbors


	def corners(self) -> list[tuple[int, int]]:
		return [(0, 0), (self.width - 1, 0),
		        (0, self.height - 1),
		        (self.width - 1, self.height - 1)]

	def start_cells(self) -> tuple[int, int]:
		#had c f cx o cy kt3ni center since khassna n7sboh how lwel
		cx, cy = self.width // 2, self.height // 2
		# up: (cx, cy - d)
		# down: (cx, cy + d)
		# right: (cx + d, cy)
		# left: (cx - d, cy)
		try:
			last_check = max(self.width, self.height)
			for d in range(last_check):
				if (0 <= cx < self.width and 0 <= cy - d < self.height):
					if not self.is_blocked(cx, cy - d):
						return (cx, cy - d)
				if (0 <= cx < self.width and 0 <= cy + d < self.height):
					if not self.is_blocked(cx, cy + d):
						return (cx, cy + d)
				if (0 <= cx + d < self.width and 0 <= cy < self.height):
					if not self.is_blocked(cx + d, cy):
						return (cx + d, cy)
				if (0 <= cx - d < self.width and 0 <= cy < self.height):
					if not self.is_blocked(cx - d, cy):
						return (cx - d, cy)
		except IndexError:
			print("good practice osf hhhhhhhhh")
			#andir return -1 -1 as a problem sign bach return type ib9a huwa
		return (-12, -12)