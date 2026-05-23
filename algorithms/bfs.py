# algorithms/bfs.py
"""
BFS — Breadth First Search (Tìm kiếm theo chiều rộng)
======================================================

Ý tưởng:
  Dùng QUEUE (FIFO). Mỗi vòng lặp lấy ô gần nhất ra,
  thêm hàng xóm chưa thăm vào cuối hàng.
  → Luôn thăm các ô "gần start" trước → đường ngắn nhất.

Đặc điểm:
  ✔ Tìm được đường NGẮN NHẤT (theo số bước)
  ✔ Đơn giản, dễ hiểu
  ✘ Không biết hướng nào gần đích → duyệt nhiều ô hơn A*

Debug: màu XANH DƯƠNG
"""

from collections import deque


def find_path(grid, start, goal):
    """
    Input : grid (0=đường, 1=tường), start=(r,c), goal=(r,c)
    Output: path = [(r,c), ...] từ start đến goal
            explored = các ô đã duyệt (dùng để vẽ debug)
    """
    if start == goal:
        return [start], []

    rows, cols = len(grid), len(grid[0])
    queue    = deque([start])
    came_from = {start: None}   # lưu "đến từ đâu" để truy vết đường đi
    explored = []

    while queue:
        cur = queue.popleft()   # FIFO: lấy từ đầu hàng
        explored.append(cur)

        if cur == goal:
            return _trace(came_from, goal), explored

        r, c = cur
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:   # 4 hướng
            nb = (r+dr, c+dc)
            if (0 <= nb[0] < rows and 0 <= nb[1] < cols
                    and grid[nb[0]][nb[1]] != 1         # không phải tường
                    and nb not in came_from):           # chưa thăm
                came_from[nb] = cur
                queue.append(nb)

    return [], explored   # không tìm thấy đường


def _trace(came_from, goal):
    """Truy vết ngược từ goal về start."""
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    return list(reversed(path))
