# PACMAN

## General Software Architecture

The project is split into a **core** (rules, data, no graphics) and a **UI** (drawing and input, no rules). The two only talk through a shared `GameState` object, so they can be developed and tested separately.

### Project structure

```
pacman-repo/
├── pac-man.py              # entry point: reads 1 argument, starts the app
├── config.json             # sample config (with # comments)
├── Makefile                # install, run, debug, clean, lint, lint-strict
├── README.md
├── .gitignore  .flake8  mypy.ini  requirements.txt
├── assets/                 # sprites, fonts
├── tests/                  # pytest (not graded)
├── packaging/              # build script/spec for itch.io
├── project_management/     # timeline, risks, team, test plan...
└── pacman/
    ├── app.py              # wires everything together, main loop
    ├── config/             # loader.py (JSON + comments), schema.py (defaults), errors.py
    ├── maze/               # provider.py (A-Maze-ing adapter), model.py, validator.py, populate.py
    ├── engine/             # models.py, game.py, states.py, scoring.py, level_manager.py, timer.py
    ├── ghosts/             # ghost.py, pathfinding.py, behaviors.py
    ├── highscore/          # store.py, validation.py
    ├── cheats/             # manager.py
    └── ui/                 # backend.py, renderer.py, input.py, hud.py, theme.py, assets.py, screens/
```

### Modules

| Module | Responsibility |
|---|---|
| `config/` | Reads the JSON-with-comments file, applies defaults, clamps invalid values and logs messages. |
| `maze/` | Adapter around the assigned A-Maze-ing package (`PERFECT=False`), internal maze model, validation, placement of pacgums, super-pacgums, ghosts and player. |
| `engine/` | Game rules: movement, collisions, scoring, lives, timer, levels, pause and the state machine. |
| `ghosts/` | Ghost behaviours (chase, frightened, eaten) and pathfinding. |
| `highscore/` | Persistent top 10 with name and score validation. |
| `cheats/` | Cheat mode for peer review. |
| `ui/` | Graphics backend, rendering, HUD, screens, keyboard input. |

### Dependency rules

- The core never imports `ui/`.
- The UI contains no game rules: it draws the state and sends actions.
- Only `maze/provider.py` imports the A-Maze-ing package.
- Only `ui/backend.py` imports the graphics library.

```
pac-man.py -> app.py -+-> config/
                      +-> engine/ -+-> maze/ -> [A-Maze-ing package]
                      |            +-> ghosts/
                      |            +-> highscore/
                      |            +-> cheats/
                      +-> ui/ -> [graphics library]   (reads engine.GameState)
```

### Game loop

1. `ui/input.py` converts key presses into actions.
2. `Game.handle_action(action)` records the intent (turn, pause, menu choice).
3. `Game.update(dt)` moves entities, checks collisions, eating, timer and level changes.
4. `Renderer.render(game.state)` draws the screen matching the current `GameStatus`.

### State machine

```
MENU <-> INSTRUCTIONS / HIGHSCORES
MENU -> PLAYING <-> PAUSED
PLAYING -> GAME_OVER (no lives left) or VICTORY (last level completed)
GAME_OVER / VICTORY -> NAME_ENTRY -> MENU
```
