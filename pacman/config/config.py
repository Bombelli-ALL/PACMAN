from pydantic import BaseModel, Field
from defaults import LEVELS
import json
from jsoncomment import JsonComment

class Level(BaseModel):
	name: str
	width: int = Field(ge=1, le=40)
	height: int = Field(ge=1, le=40)

class Conf(BaseModel):

	highscore_filename: str = Field(default="highscore.txt", pattern=r".*\.txt$")
	level: list[Level] = Field(default=LEVELS, min_length=1, max_length=4)
	lives: int = Field(default=3, ge=1, le=10)
	pacgum: int = Field(default=42, ge=1, le=42)
	points_per_pacgum: int = Field(default=10, ge=1, le=10)
	points_per_super_pacgum: int = Field(default=50, ge=1, le=50)
	points_per_ghost: int = Field(default=200, ge=1, le=200)
	seed: int = Field(default=42, ge=1, le=42)
	level_max_time: int = Field(default=90, ge=1, le=90)

class Loader:

	def conf_load(self) -> Conf:
		with open("../../config.json") as f:
			conf = JsonComment(json)
			raw_conf = conf.load(f)
		return Conf.model_validate(raw_conf)

# not done