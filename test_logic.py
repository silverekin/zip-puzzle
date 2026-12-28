"""Tests for logic.py. Run with: python test_logic.py"""

from levels import LEVELS
from logic import can_move, is_adjacent, is_solved

LEVEL_1 = LEVELS[0]
LEVEL_1_SOLUTION = [
    (1, 3), (0, 3), (0, 2), (1, 2), (1, 1), (0, 1), (0, 0), (1, 0),
    (2, 0), (3, 0), (3, 1), (2, 1), (2, 2), (2, 3), (3, 3), (3, 2),
]


def test_is_adjacent():
    assert is_adjacent((1, 1), (0, 1)) == True   # up
    assert is_adjacent((1, 1), (2, 1)) == True   # down
    assert is_adjacent((1, 1), (1, 0)) == True   # left
    assert is_adjacent((1, 1), (1, 2)) == True   # right
    assert is_adjacent((1, 1), (2, 2)) == False  # diagonal
    assert is_adjacent((1, 1), (1, 1)) == False  # same cell
    assert is_adjacent((1, 1), (1, 3)) == False  # two cells away


def test_can_move():
    start = [(1, 3)]
    assert can_move(start, (0, 3), LEVEL_1) == True    # empty neighbour
    assert can_move(start, (1, 2), LEVEL_1) == True    # next number (2)
    assert can_move(start, (0, 2), LEVEL_1) == False   # diagonal
    assert can_move(start, (3, 3), LEVEL_1) == False   # not a neighbour
    assert can_move(start, (1, 4), LEVEL_1) == False   # outside, right
    assert can_move([(1, 3), (0, 3)], (-1, 3), LEVEL_1) == False  # outside, top
    assert can_move([(1, 3), (0, 3)], (1, 3), LEVEL_1) == False   # on the path

    # 4 cannot be entered before 2 and 3.
    path = [(1, 3), (2, 3), (3, 3)]
    assert can_move(path, (3, 2), LEVEL_1) == False

    # The last number may be entered early if the others were reached.
    path = [(1, 3), (1, 2), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2)]
    assert can_move(path, (3, 2), LEVEL_1) == True

    # Every step of the solution must be allowed.
    for i in range(1, len(LEVEL_1_SOLUTION)):
        assert can_move(LEVEL_1_SOLUTION[:i], LEVEL_1_SOLUTION[i], LEVEL_1) == True


def test_is_solved():
    assert is_solved(LEVEL_1_SOLUTION, LEVEL_1) == True

    # Incomplete grid
    assert is_solved([(1, 3)], LEVEL_1) == False
    assert is_solved(LEVEL_1_SOLUTION[:-1], LEVEL_1) == False

    # All numbers reached in order, but the grid is not full
    path = [(1, 3), (1, 2), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)]
    assert is_solved(path, LEVEL_1) == False

    # Right length, but one cell is used twice and one is missing
    path = LEVEL_1_SOLUTION[:-2] + [(2, 3), (3, 2)]
    assert is_solved(path, LEVEL_1) == False

    # Full grid, but the numbers are in reverse order
    assert is_solved(LEVEL_1_SOLUTION[::-1], LEVEL_1) == False

    # Full grid, but two swapped cells break the steps
    path = LEVEL_1_SOLUTION[:]
    path[1] = LEVEL_1_SOLUTION[2]
    path[2] = LEVEL_1_SOLUTION[1]
    assert is_solved(path, LEVEL_1) == False

    # Full grid with numbers in order, but the path does not end at k
    level = {"size": 2, "numbers": {(0, 0): 1, (0, 1): 2}}
    assert is_solved([(0, 0), (0, 1), (1, 1), (1, 0)], level) == False

    # Full grid with numbers in order, but the path does not start at 1
    level = {"size": 2, "numbers": {(0, 1): 1, (1, 0): 2}}
    assert is_solved([(0, 0), (0, 1), (1, 1), (1, 0)], level) == False


test_is_adjacent()
print("is_adjacent: OK")
test_can_move()
print("can_move: OK")
test_is_solved()
print("is_solved: OK")
print("All tests passed.")
