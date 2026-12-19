"""Temporary ASCII visualizer for testing generated mazes.

Run from the repository root with:
    py -m pacman.maze.visualizer
"""

from pacman.maze.grid_gen import maze_test


NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8


def render_maze(
    maze: list[list[int]],
    entry: tuple[int, int] | None = None,
    exit: tuple[int, int] | None = None,
) -> str:
    """Render the generator's wall-bit grid as an ASCII maze."""
    if not maze or not maze[0]:
        raise ValueError("maze must contain at least one cell")

    height = len(maze)
    width = len(maze[0])
    if any(len(row) != width for row in maze):
        raise ValueError("maze rows must all have the same width")

    canvas = [[" " for _ in range(width * 2 + 1)] for _ in range(height * 2 + 1)]

    for y, row in enumerate(maze):
        for x, walls in enumerate(row):
            top, bottom = 2 * y, 2 * y + 2
            left, right = 2 * x, 2 * x + 2
            center_y, center_x = 2 * y + 1, 2 * x + 1

            if walls & NORTH:
                for column in range(left, right + 1):
                    canvas[top][column] = "#"
            if walls & SOUTH:
                for column in range(left, right + 1):
                    canvas[bottom][column] = "#"
            if walls & WEST:
                for line in range(top, bottom + 1):
                    canvas[line][left] = "#"
            if walls & EAST:
                for line in range(top, bottom + 1):
                    canvas[line][right] = "#"

            canvas[center_y][center_x] = "."

    for marker, symbol in ((entry, "S"), (exit, "E")):
        if marker is not None:
            x, y = marker
            if not (0 <= x < width and 0 <= y < height):
                raise ValueError(f"marker {marker} is outside the maze")
            canvas[2 * y + 1][2 * x + 1] = symbol

    return "\n".join("".join(line) for line in canvas)


def main() -> None:
    print(render_maze(maze_test.maze, maze_test.maze_entry, maze_test.maze_exit))
    print(f"\nShortest path: {maze_test.shortest_path}")


if __name__ == "__main__":
    main()
