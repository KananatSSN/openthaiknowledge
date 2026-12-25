"""ข้อ 7 — (f ∘ f)(x) = −1/x for x ≠ −1, 0. −1/x = cot 75° = 2 − √3 gives x = −(2 + √3) ≈ −3.73, in (−4, −3): choice 2.

``deg`` is the 75. The answer lists the intervals that meet A. ``check`` scans each interval with the printed f."""
import math

PARAMS = {'deg': 75}
ANSWER = (2,)
VARIANTS = [{'deg': 65}, {'deg': 110}, {'deg': 105}]
CHOICES = ((-3, -2), (-4, -3), (2, 3), (3, 4))


def solve(deg):
    x = -math.tan(math.radians(deg))
    return tuple(i for i, (a, b) in enumerate(CHOICES, 1) if a < x < b)


def check(deg):
    f = lambda x: 0 if x == -1 else (x - 1) / (x + 1)
    g = lambda x: f(f(x)) - 1 / math.tan(math.radians(deg))
    out = []
    for i, (a, b) in enumerate(CHOICES, 1):
        xs = [a + (b - a) * k / 200 for k in range(1, 200)]
        if any(g(u) * g(v) <= 0 for u, v in zip(xs, xs[1:])):
            out.append(i)
    return tuple(out)
