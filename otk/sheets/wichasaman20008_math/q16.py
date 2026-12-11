"""ข้อ 16 — cos 2A + 3cos 2B = −2 is cos²A + 3cos²B = 1; with cos A = √2 cos B, 5cos²B = 1. So cos B = 1/√5,
cos A = √(2/5), and cos C = −cos(A + B) = sin A sin B − cos A cos B = (2√3 − √2)/5.

cos 2A + k cos 2B = rhs and cos A = √m2 · cos B (A, B acute). ``check`` bisects B and builds A from it."""
import math
from fractions import Fraction

PARAMS = {'k': 3, 'm2': 2, 'rhs': -2}
ANSWER = (2 * math.sqrt(3) - math.sqrt(2)) / 5
TOL = 1e-9
VARIANTS = [{'rhs': -1}, {'k': 1, 'm2': 3, 'rhs': 0}, {'k': 2, 'm2': 1, 'rhs': -1}]


def solve(k=3, m2=2, rhs=-2):
    cB2 = Fraction(rhs + 1 + k, 2 * (m2 + k))
    cA2 = m2 * cB2
    if not (0 < cB2 < 1 and 0 < cA2 < 1):
        return None
    cA, cB = math.sqrt(cA2), math.sqrt(cB2)
    sA, sB = math.sqrt(1 - cA2), math.sqrt(1 - cB2)
    return sA * sB - cA * cB


def check(k=3, m2=2, rhs=-2):
    def A_of(B):
        v = math.sqrt(m2) * math.cos(B)
        return math.acos(v) if v <= 1 else None
    g = lambda B: math.cos(2 * A_of(B)) + k * math.cos(2 * B) - rhs
    grid = [j * (math.pi / 2) / 10000 for j in range(1, 10000)]
    grid = [B for B in grid if A_of(B) is not None]
    roots = []
    for lo, hi in zip(grid, grid[1:]):
        if g(lo) * g(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    if len(roots) != 1:
        return None
    B = roots[0]
    return -math.cos(A_of(B) + B)
