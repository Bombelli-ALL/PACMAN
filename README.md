# PACMAN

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
