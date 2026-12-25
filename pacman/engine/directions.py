def all_keys():
	return ["w", "d", "s", "a"]

def get_offset(key: str) -> tuple[int, int]:
	key = key.lower()
	if key == 'w':
		return (0, -1)
	if key == 'd':
			return (1, 0)
	if key == 's':
			return (0, 1)
	if key == 'a':
			return (-1, 0)
	return (0, 0)

def opposite(key: str) -> str:
	key = key.lower()
	if key == 'w':
		return ('s')
	if key == 's':
			return ('w')
	if key == 'd':
		return ('a')
	if key == 'a':
			return ('d')
	return ""

def move_from(position: tuple[int, int],
              key: str) -> tuple[int, int]:
	x, y = position
	key = key.lower()
	nx, ny = get_offset(key)
	x, y = x + nx, y + ny
	return (x, y)