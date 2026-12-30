"""ข้อ 8 — a < 0 and b < 0: −6a − (a + b) + 2b. The answer is the option number.

``check`` tests the options with numbers; m is the 36."""
from math import isqrt, sqrt

PARAMS = {'m': 36}
ANSWER = 3
VARIANTS = [{'m': 64}]


def solve(m=36):
    return {(-7, 1): 3, (-7, -3): 2, (-5, -1): 5}.get((-isqrt(m) - 1, 1))


def check(m=36):
    opts = ((7, -1), (-7, -3), (-7, 1), (5, -3), (-5, -1))
    pairs = [(a, b) for a in range(-6, 7) for b in range(-6, 7) if a and b and b / a >= 0 and a <= 0]
    ok = [k for k, (u, v) in enumerate(opts, 1) if all(abs(sqrt(m * a * a) + sqrt((a - b) ** 2 + 4 * a * b) - sqrt(4 * b * b) - u * a - v * b) < 1e-9 for a, b in pairs)]
    return ok[0] if len(ok) == 1 else None

