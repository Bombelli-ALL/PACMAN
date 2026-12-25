from pacman.maze.maze import Maze
from pacman.engine.gums import Gums
from pacman.engine.player import Player
from pacman.ghosts.ghosts import Ghost

class Game():

	def __init__(self, maze: Maze,
	             lives: int = 3,
	             points_pacgum: int = 10,
	             points_super: int = 50,
	             points_ghost: int = 200,
	             edible_ticks: int = 20,
	             respawn_ticks: int = 10):
		self.maze = maze
		self.points_pacgum = points_pacgum
		self.points_super = points_super
		self.points_ghost = points_ghost
		self.edible_ticks = edible_ticks
		self.respawn_ticks = respawn_ticks
		self.gums = Gums(maze)
		self.player = Player(maze, maze.start_cells(), lives)
		self.ghosts: list[Ghost] = []
		for corner in maze.corners():
			self.ghosts.append(Ghost(maze, corner))
		self.status = "playing"

	def update(self, key: str | None = None) -> None:
		if self.status != "playing":
			return
		if key is not None:
			self.player.queue(key)
		self.player.step()
		self.eat_gums()
		self.check_collisions()
		if self.status != "playing":
			return
		for ghost in self.ghosts:
			ghost.step(self.player.current)
			ghost.update_timers()
		self.check_collisions()
		if self.status == "playing" and self.gums.gums_c() == 0:
			self.status = "won"

	def eat_gums(self) -> None:
		eaten = self.gums.eat(self.player.current)
		if eaten is True:
			self.player.add_score(self.points_super)
			for ghost in self.ghosts:
				ghost.make_edible(self.edible_ticks)
		if eaten is False:
			self.player.add_score(self.points_pacgum)

	def check_collisions(self) -> None:
		for ghost in self.ghosts:
			if ghost.current != self.player.current:
				continue
			if ghost.state == "chasing":
				self.player.lose_life()
				if self.player.is_dead():
					self.status = "lost"
				return
			if ghost.state == "edible":
				ghost.get_eaten(self.respawn_ticks)
				self.player.add_score(self.points_ghost)