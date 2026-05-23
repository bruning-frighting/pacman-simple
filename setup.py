"""
setup.py — Cài pygame tự động.

Python 3.14+ cần pygame-ce (Community Edition) vì pygame gốc chưa có wheel.
Python 3.9–3.13 dùng pygame bình thường.

Chạy 1 lần:  python setup.py
Sau đó:      python main.py
"""
import sys, subprocess

v = sys.version_info
print(f"Python {v.major}.{v.minor} detected")

try:
    import pygame
    print(f"pygame {pygame.version.ver} already installed — ready!")
    print("Run: python main.py")
    sys.exit()
except ImportError:
    pass

pkg = "pygame-ce" if (v.major, v.minor) >= (3, 14) else "pygame"
print(f"Installing {pkg}...")
try:
    subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])
    import pygame
    print(f"\n{pkg} installed OK! Run: python main.py")
except Exception as e:
    print(f"\nFailed: {e}")
    print(f"Try manually: pip install {pkg}")
