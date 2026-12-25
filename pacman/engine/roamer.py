from pacman.maze.maze import Maze
from pacman.engine.directions import move_from, all_keys

class Entity():

	def __init__(self, maze: Maze,
	             start: tuple[int, int]):
		self.maze = maze
		self.start = start
		self.current = start
		self.direction: str | None = None

	def can_go(self, key: str) -> bool:
		return self.maze.move_check(self.current,
		                            key)

	def go(self, key: str) -> bool:
		if self.can_go(key):
			self.current = move_from(self.current, key)
			self.direction = key.lower()
			return True
		return False

	def av_moves(self) -> list[str]:
		available_moves = []
		moves = all_keys()
		for move in moves:
			if self.can_go(move):
				available_moves.append(move)
		return available_moves

	def respawn(self) -> None:
		self.current = self.start
		self.direction = None