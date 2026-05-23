# ghost.py — Ghost chỉ làm 1 việc: đuổi Pac-Man bằng thuật toán được gán
#
# Flow rõ ràng:
#   1. Mỗi RECALC_EVERY frame: gọi find_path(grid, vị_trí_ghost, vị_trí_player)
#   2. Lưu path trả về
#   3. Mỗi GHOST_SPEED ms: bước 1 ô theo path

import random
from settings import TILE, GHOST_SPEED, RECALC_EVERY, GCOL
from maze import walkable
from algorithms import FIND


class Ghost:
    def __init__(self, grid, pos, algo, index=0):
        self.grid  = grid
        self.start = pos           # vị trí spawn (để reset)
        self.algo  = algo          # tên thuật toán
        self.color = GCOL[algo]
        self.row, self.col = pos
        self.px = float(self.col * TILE)
        self.py = float(self.row * TILE)

        # Stagger: 4 ghost không bước cùng lúc
        self.move_timer   = GHOST_SPEED + index * 55
        self.recalc_count = index * 4   # so le recalc

        # Kết quả pathfinding — dùng để vẽ và di chuyển
        self.path     = []
        self.explored = []   # ô đã duyệt (chỉ dùng khi debug)

    def update(self, dt, player_pos):
        """Cập nhật mỗi frame."""

        # Tính lại đường mỗi RECALC_EVERY frame
        self.recalc_count += 1
        if self.recalc_count >= RECALC_EVERY or len(self.path) <= 1:
            self.recalc_count = 0
            self._find(player_pos)

        # Di chuyển theo timer
        self.move_timer -= dt
        if self.move_timer <= 0:
            self.move_timer = GHOST_SPEED
            self._step()

        # Lerp pixel
        self.px += (self.col * TILE - self.px) * 0.15
        self.py += (self.row * TILE - self.py) * 0.15

    def _find(self, player_pos):
        """Gọi thuật toán pathfinding, lưu kết quả."""
        start = (self.row, self.col)
        goal  = player_pos

        # Gọi đúng thuật toán qua FIND dict
        path, explored = FIND[self.algo](self.grid, start, goal)

        if path:
            self.path = path
        # Lưu explored để vẽ debug (giới hạn 200 để không chậm)
        self.explored = explored[:200]

    def _step(self):
        """Di chuyển 1 ô theo path."""
        if len(self.path) > 1:
            nr, nc = self.path[1]
            if walkable(self.grid, nr, nc):
                self.row, self.col = nr, nc
                self.path.pop(0)
            else:
                self.path = []   # path lỗi, tính lại
        elif not self.path:
            # Fallback: bước ngẫu nhiên
            opts = [(self.row+dr, self.col+dc)
                    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]
                    if walkable(self.grid, self.row+dr, self.col+dc)]
            if opts:
                self.row, self.col = random.choice(opts)

    def reset(self):
        """Hồi sinh về vị trí ban đầu."""
        self.row, self.col = self.start
        self.px, self.py = float(self.col*TILE), float(self.row*TILE)
        self.path     = []
        self.explored = []
        self.recalc_count = 0
