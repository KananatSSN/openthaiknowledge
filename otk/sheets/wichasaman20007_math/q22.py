"""ข้อ 22 — Σ(xᵢ − a)² is least at the mean: x̄ = 3 − 1 = 2, so a = 2. Then yⱼ = |2 − j| = 1, 0, 1, 2, …, 7, and
Σ|yⱼ − b| is least at their median, 3.

xᵢ = c − i/d for i = 1 … n (n odd). ``check`` minimises both sums numerically (ternary search for a, a grid scan for b)."""
from fractions import Fraction

PARAMS = {'c': 3, 'd': 5, 'n': 9}
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'c': 4}, {'d': 1}, {'c': 2, 'd': 2, 'n': 7}]


def solve(c=3, d=5, n=9):
    a = c - Fraction(n + 1, 2 * d)
    ys = sorted(abs(a - j) for j in range(1, n + 1))
    return ys[n // 2]


def check(c=3, d=5, n=9):
    xs = [c - i / d for i in range(1, n + 1)]
    F = lambda a: sum((x - a) ** 2 for x in xs)
    lo, hi = -100.0, 100.0
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, m2) if F(m1) < F(m2) else (m1, hi)
    a = (lo + hi) / 2
    ys = [abs(a - j) for j in range(1, n + 1)]
    G = lambda b: sum(abs(y - b) for y in ys)
    grid = [k / 1000 for k in range(-20000, 40001)]
    vals = [G(b) for b in grid]
    m = min(vals)
    best = [b for b, v in zip(grid, vals) if v - m < 1e-9]
    return best[0] if max(best) - min(best) < 0.01 else None
