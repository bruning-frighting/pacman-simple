# algorithms/ucs.py
"""
UCS — Uniform Cost Search (Tìm kiếm chi phí đều)
==================================================

Ý tưởng:
  Dùng PRIORITY QUEUE (min-heap). Ưu tiên ô có g(n) nhỏ nhất:
      g(n) = tổng chi phí từ start đến n

  Không có heuristic → khác A* ở chỗ đó.

Trên grid đồng nhất (mỗi bước = 1 đơn vị):
  UCS cho kết quả như BFS, nhưng dùng heap thay queue.

Ý nghĩa giáo dục:
  UCS tổng quát hơn BFS — dùng được cho đồ thị có trọng số khác nhau.
  A* = UCS + heuristic h(n) để dẫn đường nhanh hơn.

Debug: màu CAM
"""

import heapq


def find_path(grid, start, goal):
    """
    Input : grid, start, goal
    Output: path có tổng chi phí nhỏ nhất, explored
    """
    if start == goal:
        return [start], []

    rows, cols = len(grid), len(grid[0])

    # heap chứa (cost, node)
    heap      = [(0, start)]
    cost      = {start: 0}
    came_from = {start: None}
    closed    = set()
    explored  = []

    while heap:
        g, cur = heapq.heappop(heap)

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

            new_g = g + 1   # trọng số đồng đều = 1
            if new_g < cost.get(nb, 999999):
                cost[nb]      = new_g
                came_from[nb] = cur
                heapq.heappush(heap, (new_g, nb))

    return [], explored


def _trace(came_from, goal):
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    return list(reversed(path))
