"""ข้อ 6 — x²/9 − y²/16 = 1: the asymptote y = 4x/3 gives k = 8, and F₁F₂ = 10: ½·10·8 = 40.

``x`` is the 6; ``a`` and ``b`` are the 3 and 4. ``check`` uses Heron's formula."""
import math

PARAMS = {'x': 6, 'a': 3, 'b': 4}
ANSWER = 40
VARIANTS = [{'x': 3}, {'a': 5, 'b': 12}, {'a': 4, 'b': 3, 'x': 8}]


def solve(x, a, b):
    return math.sqrt(a * a + b * b) * b * x / a


def check(x, a, b):
    c = math.hypot(a, b)
    A = (x, x * b / a)
    p, q, r = math.dist(A, (c, 0)), math.dist(A, (-c, 0)), 2 * c
    s = (p + q + r) / 2
    return math.sqrt(s * (s - p) * (s - q) * (s - r))
