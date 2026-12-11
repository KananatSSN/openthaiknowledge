"""ข้อ 18 — with t = log₂ x, t + 6/t − 5 = 0 gives t² − 5t + 6 = 0, t = 2 or 3: x = 4, 8 and the sum is 12.

log_b x + p·log_x b − q = 0. ``check`` scans x on a log grid (skipping x = 1) for sign changes and bisects."""
import math

PARAMS = {'b': 2, 'p': 6, 'q': 5}
ANSWER = 12
TOL = 1e-9
VARIANTS = [{'p': 2, 'q': 3}, {'p': -3, 'q': 2}, {'b': 3, 'p': 2, 'q': 3}]


def solve(b=2, p=6, q=5):
    disc = q * q - 4 * p
    if disc < 0:
        return None
    ts = {(q + s * math.sqrt(disc)) / 2 for s in (1, -1)}
    if 0 in ts:
        return None
    return sum(b ** t for t in ts)


def check(b=2, p=6, q=5):
    g = lambda x: math.log(x) / math.log(b) + p * math.log(b) / math.log(x) - q
    roots = []
    for side in (range(-3000, 0), range(1, 3001)):
        grid = [math.exp(k / 200) for k in side]
        for lo, hi in zip(grid, grid[1:]):
            if g(lo) * g(hi) < 0:
                for _ in range(100):
                    mid = (lo + hi) / 2
                    lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
                roots.append((lo + hi) / 2)
    return sum(roots)
