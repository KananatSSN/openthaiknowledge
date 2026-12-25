"""ข้อ 9 — |a + 2b|² = 9 gives 1 + 16 + 4a·b = 9, so a·b = −2 = −|a||b|: a and b are parallel, and so are b and c. 0.

``sizes`` holds |a|, |b| and |c|. ``check`` turns a until |c| fits."""
import math

PARAMS = {'sizes': (1, 2, 3)}
ANSWER = 0
TOL = 1e-6
VARIANTS = [{'sizes': (1, 1, 2)}, {'sizes': (2, 1, 1)}, {'sizes': (3, 2, 4)}]


def solve(sizes):
    a, b, c = sizes
    dot = (c * c - a * a - 4 * b * b) / 4
    return math.sqrt(a * a * b * b - dot * dot)


def check(sizes):
    a, b, c = sizes
    third = lambda t: (-a * math.cos(t) - 2 * b, -a * math.sin(t))
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.hypot(*third(t)) > c else (lo, t)
    if math.hypot(*third(math.pi)) >= c - 1e-12:
        hi = math.pi
    return abs(b * third(hi)[1])
