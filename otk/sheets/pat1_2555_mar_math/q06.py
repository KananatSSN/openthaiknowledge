"""ข้อ 6 — with a = c + 2: c² = (c + 2)² + 25 − 5(c + 2) gives c = 19, a = 21, and the perimeter is 45.

``b`` is 5 and ``gap`` = a − c. ``check`` places the triangle and moves B."""
from fractions import Fraction

PARAMS = {'b': 5, 'gap': 2}
ANSWER = 45
VARIANTS = [{'gap': 1}, {'b': 8, 'gap': 3}, {'b': 7}]


def solve(b, gap):
    c = Fraction(gap * gap + b * b - b * gap, b - 2 * gap)
    return 2 * c + gap + b


def check(b, gap):
    dist = lambda a: ((b - a / 2) ** 2 + 0.75 * a * a) ** 0.5      # C = (0, 0), A = (b, 0), B at 60°
    lo, hi = float(gap), 1e4
    f = lambda a: a - dist(a) - gap
    assert f(lo) < 0 < f(hi)
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if f(a) < 0 else (lo, a)
    return round(lo + dist(lo) + b, 5)
