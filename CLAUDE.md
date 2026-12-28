# Zip puzzle (EE 103 bonus project)

A Zip / Numberlink game in Python with pygame. One continuous path starts at 1,
visits the numbers in order, ends at k, moves only up/down/left/right and fills
every cell exactly once.

## Commands

- Run the game: `.venv/bin/python main.py`
- Run the tests: `.venv/bin/python test_logic.py`
- pygame 2.6.1 has no ready-made package for Python 3.15; `.venv` uses Python 3.13.

## Files

- `logic.py`: rules only, never imports pygame
- `levels.py`: level data
- `main.py`: window, drawing, mouse and keyboard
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
- "Solved!" shows above the board for about 1.5 s. The path is locked and restarting
  is off, then the next level opens. Never use `time.sleep` or `pygame.time.wait`.
- A short end screen follows the last level. The window can be closed at any time.

## Working rules

- Code, comments and screen text are in English; reports to the user are in Turkish.
- Keep the look simple. Do not add ads, sound, score, accounts, hints, animal designs
  or other features that were not requested. Do not copy MeowZip's visuals.
- Do not push to GitHub or create a remote repository unless asked.
- Do not say something works unless it was run.
