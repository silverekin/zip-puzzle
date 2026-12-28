"""Bao's Bamboo Garden: main loop, screens, mouse and keyboard."""

import pygame

import art
import theme
from levels import LEVELS
from logic import can_move, is_solved

# Layout (in pixels)
WINDOW_WIDTH = 960
WINDOW_HEIGHT = 720
BOARD_TOP = 90
BOARD_SIZE = 540  # largest board size; every level is scaled to fit in it

FPS = 60
SHOW_PATH_TIME = 700  # the finished path is shown first, in milliseconds
EATING_TIME = 2300  # then Bao eats his bamboo

# Buttons of every screen: name and place
START_BUTTONS = [
    ("Start Game", pygame.Rect(175, 446, 220, 50)),
    ("Quit", pygame.Rect(175, 510, 220, 50)),
]
CONTINUE_BUTTONS = [
    ("Continue", pygame.Rect(175, 446, 220, 50)),
    ("Start Game", pygame.Rect(175, 510, 220, 50)),
    ("Quit", pygame.Rect(175, 574, 220, 50)),
]
GAME_BUTTONS = [
    ("Restart", pygame.Rect(530, 26, 110, 40)),
    ("Menu", pygame.Rect(650, 26, 100, 40)),
]
ENDING_BUTTONS = [
    ("Play Again", pygame.Rect(180, 644, 190, 48)),
    ("Main Menu", pygame.Rect(385, 644, 190, 48)),
    ("Quit", pygame.Rect(590, 644, 190, 48)),
]


# ---------- Game state ----------

def new_game():
    game = {
        "running": True,
        "screen": "menu",  # "menu", "game" or "ending"
        "can_continue": False,  # True if there is an unfinished game
    }
    start_level(game, 0)
    return game


def start_level(game, level_index):
    """Open a level (or open it again) with only the cell of 1 on the path."""
    game["level_index"] = level_index
    game["level"] = LEVELS[level_index]
    game["path"] = []
    for cell in game["level"]["numbers"]:
        if game["level"]["numbers"][cell] == 1:
            game["path"].append(cell)
    game["solved_at"] = None  # time when the level was solved
    game["dragging"] = False
    game["mouse_pos"] = None  # last mouse position of the current drag
    game["bao_pos"] = cell_center(game["level"], game["path"][0])


def start_first_level(game):
    start_level(game, 0)
    game["screen"] = "game"
    game["can_continue"] = True


def restart_level(game):
    """Restart the current level (used by the R key and the Restart button)."""
    if game["solved_at"] is None:
        start_level(game, game["level_index"])


def open_menu(game):
    """Go to the menu (used by the Esc key and the Menu button)."""
    if game["solved_at"] is None:
        game["dragging"] = False
        game["screen"] = "menu"


def open_next_level(game):
    """Open the next level, or the ending after the last level."""
    if game["level_index"] + 1 < len(LEVELS):
        start_level(game, game["level_index"] + 1)
    else:
        game["solved_at"] = None
        game["dragging"] = False
        game["can_continue"] = False
        game["screen"] = "ending"


def visit_cell(game, cell):
    """Undo or extend the path when the mouse reaches a cell."""
    if game["solved_at"] is not None:
        return

    path = game["path"]
    if len(path) >= 2 and cell == path[-2]:
        path.pop()  # moving back onto the previous cell undoes the last step
    elif can_move(path, cell, game["level"]):
        path.append(cell)
        if is_solved(path, game["level"]):
            game["solved_at"] = pygame.time.get_ticks()


def is_eating(game):
    """Return True while Bao is shown eating at the end of a level."""
    if game["solved_at"] is None:
        return False
    return pygame.time.get_ticks() - game["solved_at"] >= SHOW_PATH_TIME


def update(game):
    if game["screen"] != "game":
        return

    # Bao moves a part of the way to the end of the path in every frame.
    x, y = game["bao_pos"]
    goal_x, goal_y = cell_center(game["level"], game["path"][-1])
    game["bao_pos"] = (x + (goal_x - x) * 0.35, y + (goal_y - y) * 0.35)

    if game["solved_at"] is not None:
        passed = pygame.time.get_ticks() - game["solved_at"]
        if passed >= SHOW_PATH_TIME + EATING_TIME:
            open_next_level(game)


# ---------- Board geometry ----------

def get_board(level):
    """Return the left edge, top edge and cell size of the board."""
    cell_size = BOARD_SIZE // level["size"]
    board_width = cell_size * level["size"]
    left = (WINDOW_WIDTH - board_width) // 2
    top = BOARD_TOP + (BOARD_SIZE - board_width) // 2
    return left, top, cell_size


def cell_at(level, pos):
    """Return the cell under a mouse position (it may be outside the grid)."""
    left, top, cell_size = get_board(level)
    return ((pos[1] - top) // cell_size, (pos[0] - left) // cell_size)


def cell_center(level, cell):
    left, top, cell_size = get_board(level)
    x = left + cell[1] * cell_size + cell_size // 2
    y = top + cell[0] * cell_size + cell_size // 2
    return x, y


# ---------- Buttons ----------

def get_buttons(game):
    """Return the buttons of the open screen."""
    if game["screen"] == "game":
        return GAME_BUTTONS
    if game["screen"] == "ending":
        return ENDING_BUTTONS
    if game["can_continue"]:
        return CONTINUE_BUTTONS
    return START_BUTTONS


def press_button(game, name):
    if name == "Start Game" or name == "Play Again":
        start_first_level(game)
    elif name == "Continue":
        game["screen"] = "game"
    elif name == "Restart":
        restart_level(game)
    elif name == "Menu" or name == "Main Menu":
        open_menu(game)
    elif name == "Quit":
        game["running"] = False


def draw_buttons(screen, game):
    enabled = game["solved_at"] is None
    for name, rect in get_buttons(game):
        hovered = rect.collidepoint(pygame.mouse.get_pos()) and not game["dragging"]
        art.draw_button(screen, rect, name, hovered, enabled)


# ---------- Input ----------

def drag_to(game, new_pos):
    """Visit every cell between the last mouse position and the new one."""
    old_pos = game["mouse_pos"]
    distance_x = new_pos[0] - old_pos[0]
    distance_y = new_pos[1] - old_pos[1]

    # Walk along the line in steps of at most one pixel, so that no cell is
    # skipped when the mouse moves fast.
    steps = max(abs(distance_x), abs(distance_y))
    for i in range(1, steps + 1):
        x = old_pos[0] + round(distance_x * i / steps)
        y = old_pos[1] + round(distance_y * i / steps)
        visit_cell(game, cell_at(game["level"], (x, y)))

    game["mouse_pos"] = new_pos


def handle_mouse_down(game, pos):
    # While Bao is eating, a click only opens the next level.
    if is_eating(game):
        open_next_level(game)
        return

    for name, rect in get_buttons(game):
        if rect.collidepoint(pos):
            press_button(game, name)
            return

    if game["screen"] == "game":
        game["dragging"] = True
        game["mouse_pos"] = pos
        visit_cell(game, cell_at(game["level"], pos))


def handle_event(game, event):
    if event.type == pygame.QUIT:
        game["running"] = False

    elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        handle_mouse_down(game, event.pos)

    elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
        game["dragging"] = False

    elif event.type == pygame.MOUSEMOTION and game["dragging"]:
        if event.buttons[0]:
            drag_to(game, event.pos)
        else:
            game["dragging"] = False  # released outside the window

    elif event.type == pygame.KEYDOWN and game["screen"] == "game":
        if event.key == pygame.K_r:
            restart_level(game)
        elif event.key == pygame.K_ESCAPE:
            open_menu(game)


# ---------- Screens ----------

def draw_menu(screen):
    art.paste(screen, art.get_background(theme.CLASSIC, theme.MORNING, "menu"), 0, 0)
    art.paste(screen, art.get_menu_bao(), 545, 268)
    art.draw_title(screen, theme.GAME_NAME, 88, (WINDOW_WIDTH // 2, 78))
    art.draw_paper(screen, pygame.Rect(40, 218, 490, 200))
    for i in range(len(theme.STORY)):
        art.draw_text(screen, theme.STORY[i], 25, theme.INK, (285, 254 + i * 32))


def draw_board(screen, game, bamboo, scene):
    level = game["level"]
    path = game["path"]
    left, top, cell_size = get_board(level)
    size = level["size"]
    art.paste(screen, art.get_tray(scene, cell_size * size), left - 20, top - 20)

    for row in range(size):
        for col in range(size):
            color = scene["stone"]
            if (row, col) in path:
                color = scene["used"]
            stone = art.get_stone(color, cell_size)
            art.paste(screen, stone, left + col * cell_size, top + row * cell_size)

    centers = []
    for cell in path:
        centers.append(cell_center(level, cell))
    art.draw_moss_path(screen, centers, cell_size)

    for row, col in level["numbers"]:
        image = art.get_bamboo(bamboo, cell_size, (row, col) in path)
        art.paste(screen, image, left + col * cell_size, top + row * cell_size)

    x, y = game["bao_pos"]
    art.paste(screen, art.get_small_bao(cell_size), x - cell_size * 0.5, y - cell_size * 0.5)

    # The numbers are drawn last, so nothing can hide them.
    for row, col in level["numbers"]:
        tag = art.get_number_tag(level["numbers"][(row, col)], cell_size)
        # The tag stands in the middle, near the lower edge of its own stone.
        tag_x = left + (col + 0.5) * cell_size - tag.get_width() / 2
        tag_y = top + (row + 0.95) * cell_size - tag.get_height()
        art.paste(screen, tag, tag_x, tag_y)


def draw_solved(screen, game, bamboo):
    """Show "Solved!" and Bao eating the bamboo of this level."""
    passed = pygame.time.get_ticks() - game["solved_at"] - SHOW_PATH_TIME
    panel = pygame.Rect(260, 140, 440, 440)
    art.draw_paper(screen, panel)
    art.draw_title(screen, "Solved!", 84, (panel.centerx, panel.top + 56))
    part = min(1, passed / EATING_TIME)
    art.draw_eating_bao(screen, bamboo, part, panel.centerx - 14, panel.bottom - 56)
    art.draw_text(screen, "Click to go on", 24, theme.SOFT_INK, (panel.centerx, panel.bottom - 26))


def draw_game(screen, game):
    bamboo, scene = theme.GARDENS[game["level_index"] % len(theme.GARDENS)]
    art.paste(screen, art.get_background(bamboo, scene, "game"), 0, 0)
    art.draw_falling(screen, scene, pygame.time.get_ticks())

    sign = pygame.Rect(210, 26, 170, 40)
    title = "Level " + str(game["level_index"] + 1) + " / " + str(len(LEVELS))
    art.draw_paper(screen, sign)
    art.draw_text(screen, title, 32, theme.INK, sign.center)

    draw_board(screen, game, bamboo, scene)
    hint = pygame.Rect(180, 662, 600, 34)
    art.draw_paper(screen, hint)
    art.draw_text(screen, theme.HINT, 21, theme.SOFT_INK, hint.center)

    if is_eating(game):
        draw_solved(screen, game, bamboo)


def draw_ending(screen):
    scene = theme.FAMILY_DAY
    time = pygame.time.get_ticks()
    art.paste(screen, art.get_background(theme.GOLDEN, scene, "ending"), 0, 0)
    art.draw_falling(screen, scene, time)
    art.draw_family(screen, time)
    paper = pygame.Rect(210, 32, 540, 112)
    art.draw_paper(screen, paper)
    art.draw_text(screen, theme.ENDING[0], 40, theme.TITLE_GREEN, (paper.centerx, 70))
    art.draw_text(screen, theme.ENDING[1], 32, theme.INK, (paper.centerx, 112))


def draw(screen, game):
    if game["screen"] == "menu":
        draw_menu(screen)
    elif game["screen"] == "game":
        draw_game(screen, game)
    else:
        draw_ending(screen)
    draw_buttons(screen, game)
    pygame.display.flip()


# ---------- Main loop ----------

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption(theme.GAME_NAME)
    clock = pygame.time.Clock()
    game = new_game()

    while game["running"]:
        for event in pygame.event.get():
            handle_event(game, event)
        update(game)
        draw(screen, game)
        # More exact than clock.tick, which gave only about 50 frames on macOS.
        clock.tick_busy_loop(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
