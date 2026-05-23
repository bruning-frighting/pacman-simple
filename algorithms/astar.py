# algorithms/astar.py
"""
A* — A-Star Search (Tìm kiếm có thông tin)
===========================================

Ý tưởng:
  Dùng PRIORITY QUEUE (min-heap). Mỗi ô có điểm:
      f(n) = g(n) + h(n)
      g(n) = số bước thực đã đi từ start đến n
      h(n) = Manhattan Distance từ n đến goal (ước tính)
             h(n) = |row_n - row_goal| + |col_n - col_goal|

  Heap ưu tiên ô có f nhỏ nhất → "vừa gần start, vừa gần đích".

Đặc điểm:
  ✔ Tìm đường NGẮN NHẤT
  ✔ Duyệt ÍT Ô NHẤT nhờ heuristic "dẫn đường"
  ✔ Nhanh nhất trong 4 thuật toán

So sánh với BFS: BFS không biết hướng nào gần đích → duyệt lan toa.
                  A* biết → chỉ duyệt hướng "có vẻ đúng".

Debug: màu ĐỎ
"""

import heapq


def find_path(grid, start, goal):
    """
    Input : grid, start, goal
    Output: path tối ưu, explored
    """
    if start == goal:
        return [start], []

    rows, cols = len(grid), len(grid[0])

    # heap chứa (f, g, node)
    heap      = [(h(start, goal), 0, start)]
    g_cost    = {start: 0}     # chi phí thực từ start
    came_from = {start: None}
    closed    = set()
    explored  = []

    while heap:
        f, g, cur = heapq.heappop(heap)

        if cur in closed:
            continue
        closed.add(cur)
        explored.append(cur)

        if cur == goal:
            return _trace(came_from, goal), explored

        r, c = cur
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nb = (r+dr, c+dc)
            if not (0 <= nb[0] < rows and 0 <= nb[1] < cols):
                continue
            if grid[nb[0]][nb[1]] == 1 or nb in closed:
                continue

            new_g = g + 1
            if new_g < g_cost.get(nb, 999999):
                g_cost[nb]    = new_g
                came_from[nb] = cur
                heapq.heappush(heap, (new_g + h(nb, goal), new_g, nb))

    return [], explored


def h(a, b):
    """Manhattan Distance — heuristic của A*."""
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


def _trace(came_from, goal):
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    return list(reversed(path))
