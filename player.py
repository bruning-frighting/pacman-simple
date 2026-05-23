# player.py — Pac-Man: di chuyển theo grid
from settings import TILE, PLAYER_SPEED
from maze import walkable


class Player:
    def __init__(self, grid, pos):
        self.grid = grid
        self.row, self.col = pos
        self.px  = float(self.col * TILE)
        self.py  = float(self.row * TILE)
        self.dir  = (0, 0)   # hướng đang di chuyển liên tục
        self.want = (0, 0)   # hướng vừa nhấn phím (chỉ dùng 1 lần)
        self.timer = 0
        self.inv   = 0       # ms bất tử

    def press(self, dr, dc):
        """Gọi đúng 1 lần khi nhấn phím — KEYDOWN event."""
        self.want = (dr, dc)

    def update(self, dt, held_dir=None):
        if self.inv > 0:
            self.inv -= dt

        self.timer += dt
        if self.timer >= PLAYER_SPEED:
            self.timer -= PLAYER_SPEED
            self._step(held_dir)

        # Lerp pixel → animation mượt
        self.px += (self.col * TILE - self.px) * 0.4
        self.py += (self.row * TILE - self.py) * 0.4

    def _step(self, held_dir):
        # Ưu tiên hướng mới nhất (want), chỉ dùng 1 lần rồi xóa
        if self.want != (0, 0):
            nr, nc = self.row + self.want[0], self.col + self.want[1]
            if walkable(self.grid, nr, nc):
                self.dir = self.want
                self.row, self.col = nr, nc
            self.want = (0, 0)
            return

        # Auto-glide CHỈ KHI đang giữ phím cùng hướng
        # held_dir = None có nghĩa không giữ phím → dừng lại
        if held_dir is not None and held_dir == self.dir:
            nr, nc = self.row + self.dir[0], self.col + self.dir[1]
            if walkable(self.grid, nr, nc):
                self.row, self.col = nr, nc
            else:
                self.dir = (0, 0)
        elif held_dir is None:
            # Không giữ phím → dừng auto-glide
            self.dir = (0, 0)

    def respawn(self, pos):
        self.row, self.col = pos
        self.px, self.py = float(self.col*TILE), float(self.row*TILE)
        self.dir  = (0, 0)
        self.want = (0, 0)
        self.timer = 0
        self.inv   = 2500
