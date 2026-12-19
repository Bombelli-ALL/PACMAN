from pydantic import BaseModel, Field
from jsoncomment import JsonComment
from pathlib import Path

class Level(BaseModel):
	name: str
	width: int = Field(ge=1, le=40)
	height: int = Field(ge=1, le=40)

class Conf(BaseModel):

	highscore_filename: str = Field(pattern=r".*\.txt$")
	level: list[Level] = Field(min_length=1, max_length=4)
	lives: int = Field(ge=1, le=10)
	pacgum: int = Field(ge=1, le=42)
	points_per_pacgum: int = Field(ge=1, le=10)
	points_per_super_pacgum: int = Field(ge=1, le=50)
	points_per_ghost: int = Field(ge=1, le=200)
	seed: int = Field(ge=1, le=42)
	level_max_time: int = Field(ge=1, le=90)

class Loader:

	def __init__(self, config_path: str):
		paths = [
			Path(config_path),
			Path("/home/kali/PACMAN/pacman/config/conf_back_up.json") #tanbdloha mn b3d
		]
		for path in paths:
			try:
				self.config_path = path
				self.conf = self.conf_load()
				return
			except Exception as e:
				print(f"failed to load {path}: {e}")
		print("wa alaa fixi hhhhh")

	def conf_load(self) -> Conf:
		with self.config_path.open("r", encoding="utf-8") as f:
			parser = JsonComment()
			raw_conf = parser.load(f)
		return Conf.model_validate(raw_conf)

