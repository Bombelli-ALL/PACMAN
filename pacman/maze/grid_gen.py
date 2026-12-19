from ready_maze.mazegenerator import MazeGenerator
from pacman.config.config import Loader

test = Loader("config.json")
maze_test = MazeGenerator((test.conf.level[0].width, test.conf.level[0].height),
                          perfect=False,
						  entry_cell=(0,0),
						  exit_cell=(14,14))
maze_test.generate(1)