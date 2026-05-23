# renderer.py — Vẽ game lên màn hình Pygame
import math
import pygame
from settings import TILE, ROWS, COLS, HUD_W, DKBLUE, BLUE, YELLOW, WHITE, CYAN, DKGRAY, DIMTXT, GCOL


class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.W = COLS * TILE
        self.H = ROWS * TILE
        self._t = 0.0          # bộ đếm cho animation pellet
        self._fonts = {}

    def begin(self, dt):
        self._t += dt * 0.003
        self.screen.fill((0, 0, 0))
        # HUD background
        pygame.draw.rect(self.screen, DKGRAY, (self.W, 0, HUD_W, self.H))
        pygame.draw.line(self.screen, BLUE, (self.W, 0), (self.W, self.H), 1)

    # ── Map ─────────────────────────────────────────────────

    def draw_maze(self, grid):
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    x, y = c*TILE, r*TILE
                    pygame.draw.rect(self.screen, DKBLUE, (x, y, TILE, TILE))
                    # Viền sáng chỉ ở cạnh tiếp giáp đường đi
                    if r>0        and grid[r-1][c]!=1: pygame.draw.rect(self.screen, BLUE, (x, y, TILE, 2))
                    if r<ROWS-1   and grid[r+1][c]!=1: pygame.draw.rect(self.screen, BLUE, (x, y+TILE-2, TILE, 2))
                    if c>0        and grid[r][c-1]!=1: pygame.draw.rect(self.screen, BLUE, (x, y, 2, TILE))
                    if c<COLS-1   and grid[r][c+1]!=1: pygame.draw.rect(self.screen, BLUE, (x+TILE-2, y, 2, TILE))

    # ── Pellets ─────────────────────────────────────────────

    def draw_pellets(self, pellets):
        h = TILE // 2
        for r in range(ROWS):
            for c in range(COLS):
                if pellets[r][c]:
                    pulse = 0.8 + 0.2 * math.sin(self._t + r*1.2 + c*0.9)
                    rad   = max(2, int(TILE * 0.1 * pulse))
                    pygame.draw.circle(self.screen, YELLOW, (c*TILE+h, r*TILE+h), rad)

    # ── Pac-Man ─────────────────────────────────────────────

    def draw_player(self, player, ts):
        # Nhấp nháy khi bất tử
        if player.inv > 0 and int(player.inv/150) % 2 == 1:
            return

        cx = int(player.px) + TILE//2
        cy = int(player.py) + TILE//2
        rad = int(TILE * 0.42)

        # Góc miệng mở/đóng
        mouth = max(0.05, abs(math.sin(ts * 0.005)) * 0.28)
        angle = {(0,1):0, (0,-1):math.pi, (1,0):math.pi/2, (-1,0):-math.pi/2}.get(player.dir, 0)

        # Vẽ hình quạt
        pts = [(cx, cy)]
        for i in range(21):
            a = angle + mouth + (math.pi*2 - 2*mouth) * i / 20
            pts.append((cx + math.cos(a)*rad, cy - math.sin(a)*rad))
        pygame.draw.polygon(self.screen, CYAN, pts)

        # Mắt
        ex = int(cx + math.cos(angle - math.pi/3.5) * rad * 0.5)
        ey = int(cy - math.sin(angle - math.pi/3.5) * rad * 0.5)
        pygame.draw.circle(self.screen, (0, 20, 40), (ex, ey), max(2, int(rad*0.13)))

    # ── Ghost ───────────────────────────────────────────────

    def draw_ghost(self, ghost):
        cx = int(ghost.px) + TILE//2
        cy = int(ghost.py) + TILE//2
        rad = int(TILE * 0.42)
        col = ghost.color

        # Dome trên
        pygame.draw.ellipse(self.screen, col, (cx-rad, cy-rad, rad*2, rad*2))
        # Thân chữ nhật
        pygame.draw.rect(self.screen, col, (cx-rad, cy, rad*2, rad))
        # Răng cưa đáy
        seg = (rad*2)//3
        for i in range(3):
            bx = cx - rad + i*seg + seg//2
            pygame.draw.circle(self.screen, (0,0,0) if i%2==0 else col, (bx, cy+rad), seg//2)
        # Mắt
        for sign in (-1, 1):
            ex = cx + sign * int(rad*0.3)
            ey = cy - int(rad*0.1)
            pygame.draw.ellipse(self.screen, WHITE, (ex-4, ey-5, 8, 10))
            pygame.draw.circle(self.screen, col, (ex+sign*2, ey+2), 3)

    # ── Debug: vẽ explored nodes + path ────────────────────

    def draw_debug(self, ghost):
        col = ghost.color
        h   = TILE // 2

        # Ô đã duyệt — màu mờ
        surf = pygame.Surface((TILE-2, TILE-2), pygame.SRCALPHA)
        surf.fill((*col, 30))
        for r, c in ghost.explored:
            self.screen.blit(surf, (c*TILE+1, r*TILE+1))

        # Đường path — line màu đậm
        if len(ghost.path) > 1:
            pts = [(p[1]*TILE+h, p[0]*TILE+h) for p in ghost.path]
            pygame.draw.lines(self.screen, col, False, pts, 2)

        # Tên thuật toán
        lbl = self._font(10).render(ghost.algo.upper(), True, col)
        self.screen.blit(lbl, (int(ghost.px)+h-lbl.get_width()//2, int(ghost.py)-14))

    # ── HUD ─────────────────────────────────────────────────

    def draw_hud(self, score, lives, pellets, total, fps, debug, nodes):
        x, y = self.W + 8, 10

        y = self._row(x, y, "SCORE",   str(score),       (255,80,180))
        y = self._row(x, y, "FPS",     f"{fps:.0f}",     (200,230,255))
        y = self._row(x, y, "PELLETS", f"{pellets}/{total}", (57,255,20))
        y = self._row(x, y, "NODES",   f"{nodes:,}",     (255,155,0))

        # Mạng sống
        self._lbl(x, y, "LIVES"); y += 15
        for i in range(3):
            pygame.draw.circle(self.screen,
                               CYAN if i < lives else (25,40,60),
                               (x + 11 + i*22, y+7), 7)
        y += 24

        # Legend
        self._lbl(x, y, "GHOST ALGO"); y += 15
        for algo in ["astar","bfs","ucs"]:
            pygame.draw.rect(self.screen, GCOL[algo], (x, y+2, 8, 8))
            self._txt(x+13, y, algo.upper(), 11, DIMTXT)
            y += 14
        y += 6

        # Debug hint
        self._txt(x, y, "[TAB] " + ("DEBUG ON" if debug else "debug off"), 11,
                  (60,220,60) if debug else DIMTXT)

        # Controls (bên dưới)
        for i, h in enumerate(["WASD / ↑↓←→  move","P = pause","R = restart","TAB = debug"]):
            self._txt(x, self.H - 52 + i*13, h, 10, DIMTXT)

    # ── Overlays ────────────────────────────────────────────

    def overlay(self, lines):
        """lines = [(text, size, color), ...]"""
        s = pygame.Surface((self.W, self.H), pygame.SRCALPHA)
        s.fill((0, 0, 0, 210))
        self.screen.blit(s, (0, 0))
        cy = self.H//2 - len(lines)*20
        for txt, sz, col in lines:
            surf = self._font(sz).render(txt, True, col)
            self.screen.blit(surf, ((self.W - surf.get_width())//2, cy))
            cy += sz + 14

    def draw_menu(self):
        s = pygame.Surface((self.W, self.H), pygame.SRCALPHA)
        s.fill((2, 4, 10, 240))
        self.screen.blit(s, (0, 0))
        items = [
            ("PAC-MAN AI", 36, CYAN),
            ("Pathfinding Visualizer", 18, (255,80,180)),
            ("", 10, DIMTXT),
            ("Ghost AI:", 13, DIMTXT),
            ("Red  = A*     Blue = BFS", 13, (200,200,200)),
            ("Red = A*   Blue = BFS   Orange = UCS", 13, (200,200,200)),
            ("", 10, DIMTXT),
            ("ENTER to Start", 26, (57,255,20)),
            ("TAB = toggle debug mode", 12, DIMTXT),
        ]
        cy = 65
        for txt, sz, col in items:
            surf = self._font(sz).render(txt, True, col)
            self.screen.blit(surf, ((self.W - surf.get_width())//2, cy))
            cy += sz + 10

    # ── Helpers ─────────────────────────────────────────────

    def _font(self, sz):
        if sz not in self._fonts:
            self._fonts[sz] = pygame.font.SysFont("monospace", sz, bold=True)
        return self._fonts[sz]

    def _txt(self, x, y, t, sz=13, col=(200,230,255)):
        self.screen.blit(self._font(sz).render(str(t), True, col), (x, y))

    def _lbl(self, x, y, t):
        self._txt(x, y, t, 10, (0, 130, 170))

    def _row(self, x, y, lbl, val, col):
        self._lbl(x, y, lbl);          y += 14
        self._txt(x, y, val, 15, col); y += 20
        return y
