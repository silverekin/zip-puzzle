# Bao's Bamboo Garden (EE 103 bonus project)

A Zip / Numberlink game in Python with pygame, with a panda theme. The plain version
without the theme is the `simple-version` tag (`main` branch); the theme lives on the
`panda-theme` branch. Do not merge them unless asked. One continuous path starts at 1,
visits the numbers in order, ends at k, moves only up/down/left/right and fills
every cell exactly once.

## Commands

- Run the game: `.venv/bin/python main.py`
- Run the tests: `.venv/bin/python test_logic.py`
- pygame 2.6.1 has no ready-made package for Python 3.15; `.venv` uses Python 3.13.

## Files

- `logic.py`: rules only, never imports pygame
- `levels.py`: level data
- `main.py`: main loop, screens (`menu`, `game`, `ending`), mouse and keyboard
- `art.py`: all drawings (garden, bamboo, pandas, buttons), made with pygame code only
- `theme.py`: texts, colors, and the bamboo and scene settings of the ten levels
- `test_logic.py`: plain `assert` tests, no pytest
- `README.md`: how to play and run, AI usage; `docs/screenshot.png` is its image
- `PROMPTS.md`: every user prompt, unchanged; append each new one

## Data

- Cell: `(row, col)` tuple, starting from 0
- `path`: list of cells, never empty; it starts with the cell of 1
- `level`: dictionary with `size` and `numbers` (`{cell: number}`)
- Do not change the given level numbers. Use `len(LEVELS)`, never a fixed count.

## Logic functions

- Keep these names and parameters: `is_adjacent(a, b)`, `can_move(path, cell, level)`,
  `is_solved(path, level)`.
- The student explains them line by line on video. Use only `if`, `for`, lists,
  dictionaries and functions. No classes, lambdas, comprehensions, `all()`/`any()`
  or dense one-liners. Clear names, short comments.
- `is_solved` checks the rules; it never compares with a stored solution.
- Entering k early is allowed once the other numbers are reached.
- Undo is handled in `main.py`, not in `can_move`.

## Gameplay

- Extend the path by dragging or clicking. Going back to the previous cell undoes a step.
- Process the cells between two mouse positions so fast drags skip nothing.
- R and the on-screen Restart button restart the level; both call `restart_level`.
- After a level the finished path shows for 0.7 s, then "Solved!" and Bao eating for
  2.3 s. The path, R, Restart, Menu and Esc are off; a click while Bao eats opens the
  next level. Never use `time.sleep` or `pygame.time.wait`.
- Esc and the Menu button open the menu; Continue returns to the unfinished level.
  Progress is not saved to a file.
- A short end screen follows the last level. The window can be closed at any time.

## Working rules

- Code, comments and screen text are in English; reports to the user are in Turkish.
- Numbers, path and empty cells must stay easy to read; the theme comes second.
- A number tag stays inside its own stone and never covers Bao's face.
- Do not add ads, sound, score, accounts, hints, downloaded files or other features
  that were not requested. Do not copy MeowZip or any known panda character.
- `previews/` holds pictures for review and is not committed.
- Do not push to GitHub or create a remote repository unless asked.
- Do not say something works unless it was run.
