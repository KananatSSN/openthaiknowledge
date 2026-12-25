"""ข้อ 9 — B = −4, C = −2A and (x − 2)² + A(y − 1)² = 96 + A. With A > 1 the axes give A = 4, a = 10, b = 5, and (2, 6) is an end of
the minor axis: the distances add to 20, choice 4.

The key marks the item 9*: the stem should say A > 1. With A = ¼ (``tall`` = True) no choice is right. 92 is ``N`` and 2 is
``ratio``. The answer lists the right choices. ``check`` works from the foci."""
import math

PARAMS = {'N': 92, 'ratio': 2, 'tall': False}
ANSWER = (4,)
VARIANTS = [{'tall': True}, {'ratio': 3}, {'N': -1.75}]


def solve(N, ratio, tall):
    A = ratio ** -2 if tall else ratio ** 2
    r = N + 4 + A
    a2 = r / A if tall else r                            # the square of half the major axis
    b2 = a2 / ratio ** 2
    on = abs(25 * A - r) < 1e-9                          # (2, 6) is on the ellipse
    facts = (abs(A - 4 - 2 * A) < 1e-9, abs(1 - b2 / a2 - 3 / 25) < 1e-9, abs(4 * a2 - 25) < 1e-9,
             on and abs(4 * a2 - 400) < 1e-9)
    return tuple(i for i, f in enumerate(facts, 1) if f)


def check(N, ratio, tall):
    A = 1 / ratio ** 2 if tall else ratio ** 2
    B, C = -4, -2 * A
    g = lambda x, y: x * x + A * y * y + B * x + C * y - N

    def reach(dx, dy):
        lo, hi = 0.0, 1000.0
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if g(2 + t * dx, 1 + t * dy) < 0 else (lo, t)
        return lo
    across, up = reach(1, 0), reach(0, 1)
    a, b = max(across, up), min(across, up)
    assert abs(a - ratio * b) < 1e-6
    c = math.sqrt(a * a - b * b)
    foci = [(2 - c, 1), (2 + c, 1)] if across > up else [(2, 1 - c), (2, 1 + c)]
    total = sum(math.dist((2, 6), f) for f in foci)
    facts = (abs(A + B + C) < 1e-9, abs(c / a - math.sqrt(3) / 5) < 1e-6, abs(2 * a - 5) < 1e-6, abs(total - 20) < 1e-6)
    return tuple(i for i, f in enumerate(facts, 1) if f)
