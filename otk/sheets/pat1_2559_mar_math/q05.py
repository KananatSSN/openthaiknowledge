"""ข้อ 5 — the condition is (a² + b² − c²)² = 2a²b², so cos² C = ½, C = 45°, and 2 tan C = 2 = cosec² C: choice 2.

In general the right side has (k − 2)a²b² added, k = 2 as printed, and cos² C = k/4. The answer lists the true choices.
``check`` takes a = 2, b = 3 and finds c by bisection."""
import math

PARAMS = {'k': 2}
ANSWER = (2,)
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 2.5}]


def true_choices(C):
    s, c, t = math.sin(C), math.cos(C), math.tan(C)
    pairs = ((math.sin(2 * C), c), (2 * t, 1 / s ** 2), (1 / c + 2 * c, 4), (4 / s ** 2 - c * c, 1),
             (t * t + 2 * math.cos(2 * C), 2))
    return tuple(i for i, (x, y) in enumerate(pairs, 1) if abs(x - y) < 1e-7)


def solve(k):
    return true_choices(math.acos(math.sqrt(k) / 2))


def check(k):
    a, b = 2.0, 3.0
    g = lambda c: a ** 4 + b ** 4 + c ** 4 - 2 * (a * a + b * b) * c * c - (k - 2) * a * a * b * b
    lo, hi = b - a, math.sqrt(a * a + b * b)             # C acute
    assert g(lo) > 0 > g(hi)
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if g(c) > 0 else (lo, c)
    return true_choices(math.acos((a * a + b * b - lo * lo) / (2 * a * b)))
