"""Zip puzzle: window, drawing, mouse and keyboard."""

import pygame
import pygame.gfxdraw

from levels import LEVELS
from logic import can_move, is_solved

# Layout (in pixels)
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 720
BOARD_TOP = 90
BOARD_SIZE = 540  # largest board size; every level is scaled to fit in it
HEADER_Y = 46  # middle of the row above the board
RESTART_BUTTON = pygame.Rect(460, 26, 110, 40)

FPS = 60
SOLVED_TIME = 1500  # how long "Solved!" is shown, in milliseconds

# Colors
BACKGROUND = (246, 245, 241)
CELL_COLOR = (255, 255, 255)
FILLED_COLOR = (217, 236, 231)
GRID_COLOR = (176, 182, 186)
PATH_COLOR = (42, 143, 128)
NUMBER_COLOR = (38, 50, 56)
NUMBER_TEXT_COLOR = (255, 255, 255)
TEXT_COLOR = (38, 50, 56)
HINT_COLOR = (98, 108, 114)
BUTTON_COLOR = (255, 255, 255)
BUTTON_HOVER_COLOR = (217, 236, 231)


# ---------- Game state ----------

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


def restart_level(game):
    """Restart the current level (used by the R key and the Restart button)."""
    # The path must not change while "Solved!" is shown.
    if game["finished"] or game["solved_at"] is not None:
        return
    start_level(game, game["level_index"])


def new_game():
    game = {"finished": False}
    start_level(game, 0)
    return game


def visit_cell(game, cell):
    """Undo or extend the path when the mouse reaches a cell."""
    if game["finished"] or game["solved_at"] is not None:
        return

    path = game["path"]
    if len(path) >= 2 and cell == path[-2]:
        path.pop()  # moving back onto the previous cell undoes the last step
    elif can_move(path, cell, game["level"]):
        path.append(cell)
        if is_solved(path, game["level"]):
            game["solved_at"] = pygame.time.get_ticks()


def update(game):
    """Open the next level when "Solved!" has been shown long enough."""
    if game["finished"] or game["solved_at"] is None:
        return
    if pygame.time.get_ticks() - game["solved_at"] < SOLVED_TIME:
        return

    if game["level_index"] + 1 < len(LEVELS):
        start_level(game, game["level_index"] + 1)
    else:
        game["finished"] = True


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


def handle_event(game, event):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if RESTART_BUTTON.collidepoint(event.pos):
            restart_level(game)
        else:
            game["dragging"] = True
            game["mouse_pos"] = event.pos
            visit_cell(game, cell_at(game["level"], event.pos))

    elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
        game["dragging"] = False

    elif event.type == pygame.MOUSEMOTION and game["dragging"]:
        if event.buttons[0]:
            drag_to(game, event.pos)
        else:
            game["dragging"] = False  # released outside the window

    elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
        restart_level(game)


# ---------- Drawing ----------

def draw_text(screen, text, size, color, center):
    font = pygame.font.Font(None, size)
    image = font.render(text, True, color)
    screen.blit(image, image.get_rect(center=center))


def draw_circle(screen, center, radius, color):
    """Draw a filled circle with a smooth edge."""
    pygame.gfxdraw.aacircle(screen, center[0], center[1], radius, color)
    pygame.gfxdraw.filled_circle(screen, center[0], center[1], radius, color)


def draw_cells(screen, game):
    level = game["level"]
    left, top, cell_size = get_board(level)
    for row in range(level["size"]):
        for col in range(level["size"]):
            x = left + col * cell_size
            y = top + row * cell_size
            color = CELL_COLOR
            if (row, col) in game["path"]:
                color = FILLED_COLOR
            pygame.draw.rect(screen, color, (x, y, cell_size, cell_size))
            # One extra pixel makes neighbouring cells share their border.
            border = (x, y, cell_size + 1, cell_size + 1)
            pygame.draw.rect(screen, GRID_COLOR, border, 1)

    board_width = cell_size * level["size"]
    frame = (left - 2, top - 2, board_width + 5, board_width + 5)
    pygame.draw.rect(screen, GRID_COLOR, frame, 3)


def draw_path(screen, game):
    level = game["level"]
    path = game["path"]
    cell_size = get_board(level)[2]
    radius = cell_size // 6

    # A circle on every cell gives the line round corners and ends.
    for cell in path:
        draw_circle(screen, cell_center(level, cell), radius, PATH_COLOR)

    for i in range(1, len(path)):
        x1, y1 = cell_center(level, path[i - 1])
        x2, y2 = cell_center(level, path[i])
        if y1 == y2:
            line = (min(x1, x2), y1 - radius, abs(x1 - x2) + 1, 2 * radius + 1)
        else:
            line = (x1 - radius, min(y1, y2), 2 * radius + 1, abs(y1 - y2) + 1)
        pygame.draw.rect(screen, PATH_COLOR, line)


def draw_numbers(screen, game):
    level = game["level"]
    cell_size = get_board(level)[2]
    for cell in level["numbers"]:
        center = cell_center(level, cell)
        draw_circle(screen, center, cell_size * 3 // 10, NUMBER_COLOR)
        text = str(level["numbers"][cell])
        draw_text(screen, text, cell_size // 2, NUMBER_TEXT_COLOR, center)


def draw_restart_button(screen, game):
    color = BUTTON_COLOR
    text_color = TEXT_COLOR
    if game["solved_at"] is not None:
        text_color = GRID_COLOR  # the button does not work at this moment
    elif RESTART_BUTTON.collidepoint(pygame.mouse.get_pos()) and not game["dragging"]:
        color = BUTTON_HOVER_COLOR
    pygame.draw.rect(screen, color, RESTART_BUTTON, border_radius=10)
    pygame.draw.rect(screen, GRID_COLOR, RESTART_BUTTON, 2, border_radius=10)
    draw_text(screen, "Restart", 28, text_color, RESTART_BUTTON.center)


def draw(screen, game):
    screen.fill(BACKGROUND)
    middle = WINDOW_WIDTH // 2

    if game["finished"]:
        center_y = WINDOW_HEIGHT // 2
        draw_text(screen, "All levels solved!", 64, PATH_COLOR, (middle, center_y - 30))
        draw_text(screen, "Close the window to exit.", 28, HINT_COLOR, (middle, center_y + 30))
    else:
        title = "Level " + str(game["level_index"] + 1) + " / " + str(len(LEVELS))
        draw_text(screen, title, 38, TEXT_COLOR, (105, HEADER_Y))
        draw_restart_button(screen, game)
        draw_cells(screen, game)
        draw_path(screen, game)
        draw_numbers(screen, game)
        hint = "Drag or click to draw   |   Go back to undo   |   Restart or R to start over"
        draw_text(screen, hint, 24, HINT_COLOR, (middle, 676))
        if game["solved_at"] is not None:
            draw_text(screen, "Solved!", 60, PATH_COLOR, (middle + 32, HEADER_Y))

    pygame.display.flip()


# ---------- Main loop ----------

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Zip Puzzle")
    clock = pygame.time.Clock()
    game = new_game()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                handle_event(game, event)
        update(game)
        draw(screen, game)
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
