import random
from pacman.maze.maze import Maze
from pacman.engine.roamer import Entity
from pacman.engine.directions import opposite

class Ghost(Entity):

	def __init__(self, maze: Maze,
	             home: tuple[int, int]):
		super().__init__(maze, home)
		self.state = "chasing"
		self.edible_timer = 0
		self.respawn_timer = 0

	def make_edible(self, duration: int) -> None:
		if self.state != "eaten":
			# edible hya dik state mlli kiweli fiha zra9 ot9dar taklo
			# odik eaten hya fach kitkal okhaso irje3 rak tm
			self.state = "edible"
			self.edible_timer = duration

	def get_eaten(self, delay: int) -> None:
		self.state = "eaten"
		self.edible_timer = 0
		self.respawn_timer = delay
		self.respawn()

	def update_timers(self) -> None:
		if self.state == "edible":
			self.edible_timer -= 1
			if self.edible_timer <= 0:
				self.state = "chasing"
		elif self.state == "eaten":
			self.respawn_timer -= 1
			if self.respawn_timer <= 0:
				self.state = "chasing"

	def choose_direction(self,
	                     target: tuple[int, int] | None = None) -> str | None:
		# had target khassha algowat bach tkhdem mhm
		moves = self.av_moves()
		if not moves:
			return None
		if self.direction is not None and len(moves) > 1:
			back = opposite(self.direction)
			if back in moves:
				moves.remove(back)
		return random.choice(moves)

	def step(self, target: tuple[int, int] | None = None) -> bool:
		if self.state == "eaten":
			return False
		key = self.choose_direction(target)
		if key is None:
			return False
		return self.go(key)

	def is_edible(self) -> bool:
		return self.state == "edible"

	def is_active(self) -> bool:
		return self.state != "eaten"