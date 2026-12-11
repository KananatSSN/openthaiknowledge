"""ข้อ 17 — with t = log₂ x, t(t + 1) = log₂ 64 = 6, so t = 2 or −3: x = 4 or 1/8, sum 33/8.

x^(log₂ x + c) = N. ``check`` scans x on a log grid for sign changes of x^(log₂ x + c) − N and bisects."""
import math

PARAMS = {'N': 64, 'c': 1}
ANSWER = 4.125
TOL = 1e-9
VARIANTS = [{'N': 4, 'c': 0}, {'N': 8, 'c': 2}, {'N': 2}]


def solve(N=64, c=1):
    k = math.log2(N)
    disc = c * c + 4 * k
    if disc < 0:
        return None
    ts = {(-c + s * math.sqrt(disc)) / 2 for s in (1, -1)}
    return sum(2 ** t for t in ts)


def check(N=64, c=1):
    g = lambda x: math.log(x) * (math.log(x) / math.log(2) + c) - math.log(N)   # log of x^(…) − log N
    grid = [2 ** (k / 100) for k in range(-2000, 2001)]
    roots = []
    for lo, hi in zip(grid, grid[1:]):
        if g(lo) == 0:
            roots.append(lo)
        elif g(lo) * g(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    return sum(roots)
