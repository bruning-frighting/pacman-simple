# Pac-Man AI Pathfinding Visualizer

Demo trực quan 4 thuật toán tìm đường AI trên game Pac-Man.

---

## Cài đặt

```bash
python setup.py      # tự động cài pygame / pygame-ce
python main.py       # chạy game
```

Hoặc cài thủ công:
```bash
pip install pygame-ce    # Python 3.14+
pip install pygame       # Python 3.9 – 3.13
```

---

## Điều khiển

| Phím | Hành động |
|------|-----------|
| WASD / ↑↓←→ | Di chuyển |
| P / Esc | Pause |
| R | Restart |
| M | Menu |
| TAB | Bật/tắt debug (xem đường AI) |

---

## 4 Ghost — 4 Thuật toán

| Ghost | Màu | Thuật toán |
|-------|-----|-----------|
| Ghost 0 | Đỏ | **A\*** — heap, f=g+h, ít node nhất |
| Ghost 1 | Xanh dương | **BFS** — queue FIFO, theo lớp |
| Ghost 2 | Xanh lá | **DFS** — stack LIFO, đi sâu |
| Ghost 3 | Cam | **UCS** — heap, f=g, không heuristic |

**Nhấn TAB** để thấy ô đã duyệt và đường path của từng ghost.

---

## Cấu trúc

```
pacman_ai/
├── main.py           Game loop: events → update → draw
├── settings.py       Hằng số và map
├── maze.py           Grid và pellet
├── player.py         Di chuyển Pac-Man
├── ghost.py          Ghost AI
├── collision.py      Va chạm
├── renderer.py       Vẽ Pygame
├── setup.py          Cài pygame tự động
└── algorithms/
    ├── bfs.py        Queue FIFO → ngắn nhất
    ├── dfs.py        Stack LIFO → không tối ưu
    ├── astar.py      Heap + Manhattan → nhanh nhất
    └── ucs.py        Heap, không heuristic
```

---

## So sánh thuật toán (map 21×21, cùng start/goal)

| Thuật toán | Đường | Nodes duyệt |
|-----------|-------|-------------|
| BFS | 24 bước ✓ | 198 |
| DFS | 110 bước ✗ | 134 |
| A\* | 24 bước ✓ | **46** |
| UCS | 24 bước ✓ | 196 |

A\* tối ưu và nhanh nhất nhờ heuristic Manhattan Distance.
DFS không tối ưu nhưng dùng ít bộ nhớ nhất.
