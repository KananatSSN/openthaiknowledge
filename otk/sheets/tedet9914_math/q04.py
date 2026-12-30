"""ข้อ 4 — −3a + 6b − 2b. The answer is the option number.

``check`` tests the options with numbers; m is the 6."""
from math import sqrt

PARAMS = {'m': 6}
ANSWER = 2
VARIANTS = [{'m': 10}]


def solve(m=6):
    return {(-3, -4): 1, (-3, 4): 2, (-3, 8): 3, (3, 4): 4, (3, 8): 5}[-3, m - 2]


def check(m=6):
    opts = ((-3, -4), (-3, 4), (-3, 8), (3, 4), (3, 8))
    ok = [k for k, (u, v) in enumerate(opts, 1)
          if all(sqrt((3 * a) ** 2) + m * sqrt(b * b) - sqrt((-2 * b) ** 2) == u * a + v * b for a in (-1, -2, -5) for b in (1, 3))]
    return ok[0] if len(ok) == 1 else None

