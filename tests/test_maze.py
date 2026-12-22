"""Quick tests for pacman/maze/maze.py. Run from the project root:
    py -m tests.test_maze
"""
from ready_maze.mazegenerator import MazeGenerator
from pacman.maze.maze import Maze


def make(size: int, seed: int = 42) -> Maze:
    """Build a Maze of size x size from the generator."""
    return Maze(MazeGenerator((size, size), perfect=False, seed=seed).maze)


def test_init_size() -> None:
    m = Maze(MazeGenerator((20, 15), perfect=False, seed=42).maze)
    assert (m.width, m.height) == (20, 15), (m.width, m.height)


def test_init_empty_grid_exits() -> None:
    try:
        Maze([])
    except SystemExit:
        return
    raise AssertionError("Maze([]) should have exited")


def test_is_blocked() -> None:
    m = make(15)
    assert m.is_blocked(4, 5) is True      # F cell (the 42)
    assert m.is_blocked(0, 0) is False     # value 9
    assert m.is_blocked(7, 7) is False     # value A


def test_move_check() -> None:
    m = make(15)
    # (0,0) = 9 -> walls North + West
    assert not m.move_check((0, 0), "W")
    assert not m.move_check((0, 0), "A")
    assert m.move_check((0, 0), "D")
    assert m.move_check((0, 0), "S")
    # lowercase works the same
    assert m.move_check((0, 0), "d") and not m.move_check((0, 0), "w")
    # (0,1) = 8 -> only West wall
    assert m.move_check((0, 1), "W")
    assert m.move_check((0, 1), "D")
    assert m.move_check((0, 1), "S")
    assert not m.move_check((0, 1), "A")
    # blocked cell (4,5): nothing allowed
    for key in "WDSA":
        assert not m.move_check((4, 5), key)
    # unknown key
    assert not m.move_check((0, 0), "X")


def test_neighbors_known_cells() -> None:
    m = make(15)
    assert m.neighbors((0, 0)) == [(1, 0), (0, 1)], m.neighbors((0, 0))
    assert m.neighbors((0, 1)) == [(0, 0), (1, 1), (0, 2)], m.neighbors((0, 1))
    assert m.neighbors((4, 5)) == []


def test_neighbors_consistency() -> None:
    """Every neighbor is inside the grid, walkable, and the link is two-way."""
    for size in (15, 20, 25, 30):
        m = make(size)
        for y in range(m.height):
            for x in range(m.width):
                if m.is_blocked(x, y):
                    continue
                for nx, ny in m.neighbors((x, y)):
                    assert 0 <= nx < m.width and 0 <= ny < m.height, \
                        (size, (x, y), (nx, ny))
                    assert not m.is_blocked(nx, ny), (size, (x, y), (nx, ny))
                    assert (x, y) in m.neighbors((nx, ny)), \
                        (size, (x, y), (nx, ny))


def test_corners() -> None:
    assert make(15).corners() == [(0, 0), (14, 0), (0, 14), (14, 14)]
    assert make(30).corners() == [(0, 0), (29, 0), (0, 29), (29, 29)]
    m = Maze(MazeGenerator((20, 15), perfect=False, seed=42).maze)
    assert m.corners() == [(0, 0), (19, 0), (0, 14), (19, 14)]
    for c in make(15).corners():
        assert not make(15).is_blocked(*c)


def test_start_cells() -> None:
    assert make(15).start_cells() == (7, 7)
    found_blocked_center = 0
    for size in range(14, 41):
        for seed in (1, 42, 99):
            m = make(size, seed)
            s = m.start_cells()
            assert s != (-12, -12), (size, seed)
            assert not m.is_blocked(*s), (size, seed, s)
            assert s == m.start_cells(), (size, seed)  # deterministic
            cx, cy = m.width // 2, m.height // 2
            if m.is_blocked(cx, cy):
                found_blocked_center += 1
                assert abs(s[0] - cx) + abs(s[1] - cy) <= 4, (size, s)
    print(f"  (center was blocked in {found_blocked_center} cases)")


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items())
             if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"PASS  {name}")
        except AssertionError as e:
            failed += 1
            print(f"FAIL  {name}  {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    raise SystemExit(1 if failed else 0)