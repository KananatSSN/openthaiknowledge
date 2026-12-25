"""ข้อ 8 — (2/3)^(sin θ + 2 cos² θ − 1) = 1 gives 2 sin² θ − sin θ − 1 = 0, sin θ = −½, θ = 210°. 3·(1/3) − 2 sin 630° = 1 + 2 = 3.

The expression asked is a·tan² θ + b·sin 3θ. ``check`` finds θ by bisection on the printed equation."""
import math

PARAMS = {'a': 3, 'b': -2}
ANSWER = 3
VARIANTS = [{'a': 6}, {'b': 1}, {'a': 9, 'b': 5}]


def solve(a, b):
    s = -0.5
    return a * s * s / (1 - s * s) + b * (3 * s - 4 * s ** 3)


def check(a, b):
    g = lambda t: math.log(3 * 2 ** math.sin(t) * (4 / 9) ** (math.cos(t) ** 2)) - math.log(2 * 3 ** math.sin(t))
    lo, hi = math.pi + 1e-9, 1.5 * math.pi - 1e-9
    assert g(lo) * g(hi) < 0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if g(t) * g(lo) > 0 else (lo, t)
    return a * math.tan(lo) ** 2 + b * math.sin(3 * lo)
