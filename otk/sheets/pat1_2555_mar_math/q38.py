"""ข้อ 38 — twice the second less the first: 3(f ∘ g)(x) = 6x² + 6x + 9, so f(g(x)) = 2x² + 2x + 3 = 2g(x) − 3 and f(383) = 763.

383 is ``t``. ``check`` solves the two equations at the x with g(x) = t."""
import math

PARAMS = {'t': 383}
ANSWER = 763
VARIANTS = [{'t': 5}, {'t': 23}, {'t': 100}]


def solve(t):
    return 2 * t - 3


def check(t):
    values = []
    for s in (1, -1):
        x = (-1 + s * math.sqrt(1 + 4 * (t - 3))) / 2
        assert abs(x * x + x + 3 - t) < 1e-9
        p, q = 6 * x * x - 10 * x + 17, 6 * x * x - 2 * x + 13       # u + 2v = p, 2u + v = q
        values.append((2 * q - p) / 3)
    assert abs(values[0] - values[1]) < 1e-6
    return round(values[0], 6)
