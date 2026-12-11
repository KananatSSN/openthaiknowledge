"""ข้อ 3 — arcsin(x² − 3x + 1) = −π/2 forces x² − 3x + 1 = −1, i.e. (x − 1)(x − 2) = 0: the sum is 3.

k·arcsin(x² + bx + c) + π = 0. ``check`` bisects x² + bx + c − sin(−π/k) for its real roots and confirms each one in
the original equation."""
import math

PARAMS = {'b': -3, 'c': 1, 'k': 2}
ANSWER = 3
TOL = 1e-9
VARIANTS = [{'b': -5, 'c': 4}, {'b': -4, 'c': 0, 'k': 6}, {'b': 1, 'c': -2, 'k': 3}]


def solve(b=-3, c=1, k=2):
    u = -math.sin(math.pi / k)
    disc = b * b - 4 * (c - u)
    if disc < 0:
        return None
    return -b if disc > 0 else -b / 2


def check(b=-3, c=1, k=2):
    u = math.sin(-math.pi / k)
    h = lambda x: x * x + b * x + c - u
    grid = [j / 100 for j in range(-5000, 5001)]
    roots = []
    for lo, hi in zip(grid, grid[1:]):
        if h(lo) == 0:
            roots.append(lo)
        elif h(lo) * h(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if h(lo) * h(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    for x in roots:
        v = max(-1.0, min(1.0, x * x + b * x + c))
        assert abs(k * math.asin(v) + math.pi) < 1e-6
    return sum(roots) if roots else None
