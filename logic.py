"""Game rules for the Zip puzzle. This file does not use pygame.

A cell is a (row, col) tuple, a path is a list of cells, and a level is a
dictionary with "size" and "numbers".
"""


def is_adjacent(a, b):
    """Return True if cells a and b are next to each other (not diagonal)."""
    row_distance = abs(a[0] - b[0])
    col_distance = abs(a[1] - b[1])

    # Neighbours are exactly one step apart in total.
    return row_distance + col_distance == 1


def can_move(path, cell, level):
    """Return True if the path can be extended to cell."""
    size = level["size"]
    numbers = level["numbers"]
    row = cell[0]
    col = cell[1]

    # The cell must be inside the grid.
    if row < 0 or row >= size:
        return False
    if col < 0 or col >= size:
        return False

    # The cell must be next to the last cell of the path.
    last_cell = path[-1]
    if not is_adjacent(last_cell, cell):
        return False

    # The cell must not be on the path already.
    if cell in path:
        return False

    # A numbered cell must be the next number in order.
    if cell in numbers:
        numbers_reached = 0
        for visited_cell in path:
            if visited_cell in numbers:
                numbers_reached = numbers_reached + 1
        if numbers[cell] != numbers_reached + 1:
            return False

    return True


def is_solved(path, level):
    """Return True if the path is a complete and correct solution."""
    size = level["size"]
    numbers = level["numbers"]

    # The path must have as many cells as the grid.
    if len(path) != size * size:
        return False

    # Every cell of the grid must be on the path.
    # Together with the length check, this means each cell is used once.
    for row in range(size):
        for col in range(size):
            if (row, col) not in path:
                return False

    # Every step must go to a neighbouring cell.
    for i in range(1, len(path)):
        if not is_adjacent(path[i - 1], path[i]):
            return False

    # The numbers must appear in the order 1, 2, 3, ..., k.
    next_number = 1
    for cell in path:
        if cell in numbers:
            if numbers[cell] != next_number:
                return False
            next_number = next_number + 1

    # The path must start at 1 and end at k, the largest number.
    first_cell = path[0]
    last_cell = path[-1]
    if first_cell not in numbers or last_cell not in numbers:
        return False
    if numbers[first_cell] != 1 or numbers[last_cell] != len(numbers):
        return False

    return True
