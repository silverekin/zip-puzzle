# Zip Puzzle

A small Zip (Numberlink) puzzle game written in Python with pygame. It was made as the bonus project for EE 103 Introduction to Programming at Izmir Institute of Technology.

![A 6x6 level with a half-drawn path](docs/screenshot.png)

## Rules

Some cells of a square grid contain the numbers 1, 2, 3, ..., k. Draw one continuous path that:

- starts at 1, passes through the numbers in order and ends at k,
- moves only up, down, left or right,
- fills every cell exactly once.

There are 10 levels, from 4x4 to 7x7.

## Install and run

Python 3.13 is recommended. The game uses `pygame==2.6.1`, which has no ready-made package for Python 3.15, so installing it there fails.

Download or clone this repository, open a terminal in the project folder and run the commands for your system.

**macOS / Linux**

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

**Windows**

```bat
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
```

## Controls

| Action | How |
|---|---|
| Extend the path | Drag with the left mouse button, or click a neighbouring cell |
| Undo the last step | Go back to the previous cell |
| Restart the level | Click the **Restart** button or press **R** |

When a level is solved, "Solved!" appears and the next level opens by itself.

## Files

| File | Content |
|---|---|
| `logic.py` | Game rules, without pygame: `is_adjacent`, `can_move`, `is_solved` |
| `levels.py` | Level data |
| `main.py` | Window, drawing, mouse and keyboard |
| `test_logic.py` | Tests for the three logic functions |
| `PROMPTS.md` | The prompts given to Claude Code |
| `CLAUDE.md` | Project notes for Claude Code |

## Tests

The tests use plain `assert` statements. After the installation above, run this on macOS / Linux:

```bash
python test_logic.py
```

On Windows, run `.venv\Scripts\python test_logic.py`.

## AI usage

The code in this repository was written by [Claude Code](https://claude.com/claude-code). The planning, the prompts and the level data were prepared in a separate Claude chat.

Three example prompts, shortened and translated from Turkish:

1. > `can_move(path, cell, level)`: True if the path can be extended to this cell. False if the cell is outside the grid, not next to the last cell of the path, already on the path, or a number whose turn has not come.
2. > When the mouse moves fast, pygame can skip the cells in between. Process the cells between two mouse positions in order too.
3. > The button and the R key should call the same function. Do not write the restart code twice.

The full original prompts are in [PROMPTS.md](PROMPTS.md).
