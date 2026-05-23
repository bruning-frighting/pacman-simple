# algorithms/__init__.py
from algorithms.bfs   import find_path as bfs
from algorithms.astar import find_path as astar
from algorithms.ucs   import find_path as ucs

FIND = {"bfs": bfs, "astar": astar, "ucs": ucs}
