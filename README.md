# Bao's Bamboo Garden

A small Zip (Numberlink) puzzle game written in Python with pygame. Bao, a little panda, collects bamboo for a hungry family in ten temple gardens. There is one rule: follow the numbers, and step on every stone just once.

The game was made as the bonus project for EE 103 Introduction to Programming at Izmir Institute of Technology.

Author: Ekin (silverekin)

![Level 7, a red bamboo garden with a half-drawn path](docs/screenshot.png)

## Rules

Some cells of a square grid contain the numbers 1, 2, 3, ..., k. Draw one continuous path that:

- starts at 1, passes through the numbers in order and ends at k,
- moves only up, down, left or right,
- fills every cell exactly once.

There are 10 levels, from 4x4 to 7x7. Every level has its own bamboo and scenery.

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
| Start, continue or quit | Use the buttons of the main menu |
| Extend the path | Drag with the left mouse button, or click a neighbouring cell |
| Undo the last step | Go back to the previous cell |
| Restart the level | Click the **Restart** button or press **R** |
| Go back to the menu | Click the **Menu** button or press **Esc** |
| Skip the eating scene | Click while Bao is eating |

When a level is solved, "Solved!" appears, Bao eats the bamboo and the next level opens by itself. After going back to the menu, **Continue** returns to the same level with the same path. Progress is lost when the game is closed.

## Files

| File | Content |
|---|---|
| `logic.py` | Game rules, without pygame: `is_adjacent`, `can_move`, `is_solved` |
| `levels.py` | Level data |
| `main.py` | Main loop, screens, mouse and keyboard |
| `art.py` | Drawings: garden, bamboo, pandas and buttons |
| `theme.py` | Texts, colors and the look of each level |
| `test_logic.py` | Tests for the three logic functions |
| `PROMPTS.md` | The prompts given to Claude Code |
| `CLAUDE.md` | Project notes for Claude Code |

All pictures are drawn with pygame code. The game uses no image, font or sound files.

## Tests

The tests use plain `assert` statements. After the installation above, run this on macOS / Linux:

```bash
python test_logic.py
```

On Windows, run `.venv\Scripts\python test_logic.py`.

## AI usage

The code in this repository was written by [Claude Code](https://claude.com/claude-code). The planning, the prompts and the level data were prepared in a separate Claude chat. The narration draft and the editing of the demo video were also done with Claude.

Three example prompts, shortened and translated from Turkish:

1. > `can_move(path, cell, level)`: True if the path can be extended to this cell. False if the cell is outside the grid, not next to the last cell of the path, already on the path, or a number whose turn has not come.
2. > When the mouse moves fast, pygame can skip the cells in between. Process the cells between two mouse positions in order too.
3. > The button and the R key should call the same function. Do not write the restart code twice.

The full original prompts are in [PROMPTS.md](PROMPTS.md).
