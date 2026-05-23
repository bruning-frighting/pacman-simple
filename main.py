# main.py — Game loop chính
import sys
import pygame

from settings  import TILE, ROWS, COLS, HUD_W, FPS, TITLE
from settings  import PLAYER_START, GHOST_STARTS, GHOST_ALGOS
from settings  import PT_PELLET, PT_GHOST, LIVES, DIMTXT

from maze      import new_grid, new_pellets, count
from player    import Player
from ghost     import Ghost
from collision import hit_ghost, eat_pellet
from renderer  import Renderer

# Phím hướng
KEYS = {
    pygame.K_UP:    (-1, 0), pygame.K_w: (-1, 0),
    pygame.K_DOWN:  ( 1, 0), pygame.K_s: ( 1, 0),
    pygame.K_LEFT:  ( 0,-1), pygame.K_a: ( 0,-1),
    pygame.K_RIGHT: ( 0, 1), pygame.K_d: ( 0, 1),
}


def main():
    pygame.init()
    screen = pygame.display.set_mode((COLS*TILE + HUD_W, ROWS*TILE))
    pygame.display.set_caption(TITLE)
    clock  = pygame.time.Clock()
    R      = Renderer(screen)

    # ── Biến game — dùng dict để nonlocal không cần thiết ─────
    G = {
        "state":  "menu",   # "menu"|"play"|"pause"|"over"|"win"
        "debug":  False,
        "score":  0,
        "lives":  LIVES,
        "nodes":  0,
        "ts":     0.0,
        "grid":   None,
        "pellets":None,
        "player": None,
        "ghosts": [],
        "total":  0,
    }

    # ── Khởi tạo màn chơi ─────────────────────────────────────
    def init(keep=False):
        G["grid"]    = new_grid()
        G["pellets"] = new_pellets()

        # Xóa pellet tại vị trí spawn
        for r, c in [PLAYER_START] + list(GHOST_STARTS):
            G["pellets"][r][c] = False

        G["player"] = Player(G["grid"], PLAYER_START)
        G["ghosts"] = [Ghost(G["grid"], GHOST_STARTS[i], GHOST_ALGOS[i], i)
                       for i in range(len(GHOST_ALGOS))]
        G["total"]  = count(G["pellets"])

        # FIX BUG 2: nonlocal không nằm trong if block nữa
        # → reset unconditionally nếu keep=False
        if not keep:
            G["score"] = 0
            G["lives"] = LIVES
            G["nodes"] = 0

    # ── Vòng lặp chính ────────────────────────────────────────
    while True:
        dt       = clock.tick(FPS)
        G["ts"] += dt

        # ── EVENTS ────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN:
                k     = event.key
                state = G["state"]

                # FIX BUG 1: chỉ set want, KHÔNG tự động bắt đầu di chuyển
                # Player chỉ bước khi timer đủ trong update()
                if state == "play" and k in KEYS:
                    G["player"].press(*KEYS[k])

                # Các phím điều khiển game state
                # Dùng if/elif riêng, không lồng với block di chuyển
                if state == "menu":
                    if k in (pygame.K_RETURN, pygame.K_SPACE):
                        init(); G["state"] = "play"
                    elif k == pygame.K_TAB:
                        G["debug"] = not G["debug"]

                elif state == "play":
                    if k in (pygame.K_p, pygame.K_ESCAPE):
                        G["state"] = "pause"
                    elif k == pygame.K_TAB:
                        G["debug"] = not G["debug"]

                elif state == "pause":
                    if k in (pygame.K_p, pygame.K_ESCAPE):
                        G["state"] = "play"
                    elif k == pygame.K_r:
                        init(); G["state"] = "play"

                elif state == "over":
                    # FIX BUG 2: init() giờ không crash nữa
                    if k == pygame.K_r:
                        init(); G["state"] = "play"
                    elif k == pygame.K_m:
                        G["state"] = "menu"

                elif state == "win":
                    if k in (pygame.K_RETURN, pygame.K_SPACE):
                        init(keep=True); G["state"] = "play"
                    elif k == pygame.K_m:
                        G["state"] = "menu"

        # ── UPDATE ────────────────────────────────────────────
        if G["state"] == "play":
            player  = G["player"]
            pellets = G["pellets"]
            ghosts  = G["ghosts"]

            # Đọc phím đang giữ trực tiếp mỗi frame
            # → player biết khi nào nhả phím để dừng auto-glide
            pressed  = pygame.key.get_pressed()
            held_dir = next((d for k, d in KEYS.items() if pressed[k]), None)

            player.update(dt, held_dir)

            if eat_pellet(player, pellets):
                G["score"] += PT_PELLET

            if count(pellets) == 0:
                G["state"] = "win"
                continue

            player_pos = (player.row, player.col)
            for g in ghosts:
                g.update(dt, player_pos)
                G["nodes"] += len(g.explored)
                g.explored = []

            for g in ghosts:
                if hit_ghost(player, g) and player.inv <= 0:
                    G["lives"] -= 1
                    if G["lives"] <= 0:
                        G["state"] = "over"
                    else:
                        player.respawn(PLAYER_START)
                    break

        # ── DRAW ──────────────────────────────────────────────
        R.begin(dt)
        state = G["state"]

        if state == "menu":
            R.draw_maze(new_grid())
            R.draw_menu()
        else:
            R.draw_maze(G["grid"])
            R.draw_pellets(G["pellets"])

            if G["debug"]:
                for g in G["ghosts"]: R.draw_debug(g)

            for g in G["ghosts"]: R.draw_ghost(g)
            R.draw_player(G["player"], G["ts"])
            R.draw_hud(G["score"], G["lives"],
                       count(G["pellets"]), G["total"],
                       clock.get_fps(), G["debug"], G["nodes"])

            if state == "pause":
                R.overlay([
                    ("PAUSED", 34, (0,200,255)),
                    ("P  tiep tuc   R  choi lai", 14, DIMTXT),
                ])
            elif state == "over":
                R.overlay([
                    ("GAME OVER", 36, (255,60,100)),
                    (f"Score: {G['score']}", 22, (0,200,255)),
                    ("R = choi lai     M = menu", 14, DIMTXT),
                ])
            elif state == "win":
                R.overlay([
                    ("YOU WIN!", 36, (57,255,20)),
                    (f"Score: {G['score']}", 22, (0,200,255)),
                    ("ENTER = man tiep   M = menu", 14, DIMTXT),
                ])

        pygame.display.flip()


if __name__ == "__main__":
    main()
