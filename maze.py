# maze.py — Map và pellet
import copy
from settings import MAP, ROWS, COLS


def new_grid():
    """Trả về bản sao của MAP gốc."""
    return copy.deepcopy(MAP)


def new_pellets():
    """
    Tạo bản đồ pellet: mọi ô đi được (!=1) đều có pellet.
    Trả về mảng 2D: True=có pellet, False=không có.
    """
    return [[MAP[r][c] != 1 for c in range(COLS)] for r in range(ROWS)]


def count(pellets):
    """Đếm pellet còn lại."""
    return sum(cell for row in pellets for cell in row)


def walkable(grid, r, c):
    """Ô (r,c) có đi được không?"""
    return 0 <= r < ROWS and 0 <= c < COLS and grid[r][c] != 1
