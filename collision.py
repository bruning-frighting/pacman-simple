# collision.py — Va chạm dùng toạ độ grid (chính xác, không pixel)


def hit_ghost(player, ghost):
    """Pac-Man và ghost có cùng ô không?"""
    return player.row == ghost.row and player.col == ghost.col


def eat_pellet(player, pellets):
    """
    Xóa pellet tại vị trí Pac-Man.
    Trả về True nếu vừa ăn pellet, False nếu không.
    """
    r, c = player.row, player.col
    if pellets[r][c]:
        pellets[r][c] = False
        return True
    return False
