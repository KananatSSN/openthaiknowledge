"""ข้อ 11 — x = −1/2 is a root (rational root theorem), and 8x³ + 6x² − 5x − 3 = (2x + 1)(4x − 3)(x + 1): roots −1,
−1/2, 3/4, so x₁ + x₃ = −1 + 3/4 = −1/4.

``coef`` high to low. ``solve`` collects rational roots ±p/q; ``check`` finds the real roots numerically."""
from fractions import Fraction

PARAMS = {'coef': (8, 6, -5, -3)}
ANSWER = Fraction(-1, 4)
TOL = 1e-9
VARIANTS = [{'coef': (1, 0, -7, 6)}, {'coef': (2, -3, -11, 6)}, {'coef': (3, -14, 7, 4)}]


def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def solve(coef=(8, 6, -5, -3)):
    P = lambda x: sum(c * x ** (len(coef) - 1 - i) for i, c in enumerate(coef))
    roots = sorted({s * Fraction(p, q) for p in divisors(coef[-1]) for q in divisors(coef[0]) for s in (1, -1)
                    if P(s * Fraction(p, q)) == 0})
    return roots[0] + roots[-1] if len(roots) == 3 else None


def check(coef=(8, 6, -5, -3)):
    P = lambda x: sum(c * x ** (len(coef) - 1 - i) for i, c in enumerate(coef))
    grid = [k / 997 for k in range(-20000, 20001)]
    roots = []
    for lo, hi in zip(grid, grid[1:]):
        if P(lo) == 0:
            roots.append(lo)
        elif P(lo) * P(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if P(lo) * P(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    return roots[0] + roots[-1] if len(roots) == 3 else None
