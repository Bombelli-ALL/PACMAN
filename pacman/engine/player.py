from pacman.maze.maze import Maze
from pacman.engine.roamer import Entity
from pacman.engine.directions import all_keys

class Player(Entity):

	def __init__(self, maze: Maze,
	             start: tuple[int, int],
	             lives: int):
		super().__init__(maze, start)
		self.lives = lives
		self.score = 0
		self.queued: str | None = None

	def queue(self, key: str) -> None:
		key = key.lower()
		if key in all_keys():
			self.queued = key

	def step(self) -> bool:
		# ila kan turn possible katakhdo oktkhwi 3lya
		if self.queued is not None and self.can_go(self.queued):
			self.direction = self.queued
			self.queued = None
		# oktb9a ghada l7ayat
		if self.direction is not None:
			return self.go(self.direction)
		return False

	def lose_life(self) -> None:
		self.lives -= 1
		self.respawn()
		self.queued = None

	def add_score(self, points: int) -> None:
		self.score += points

	def is_dead(self) -> bool:
		return self.lives <= 0