"""ข้อ 12 — x² + 4x − 8 = 0. The answer is the option number.

``check`` puts the options into the equation; d is Dylan's root 2."""
from math import sqrt

PARAMS = {'d': 2}
ANSWER = 1
VARIANTS = [{'d': 3}]


def solve(d=2):
    return 1 if 4 + 4 * d == 12 else None


def check(d=2):
    b, c = 7 - 3, -4 * d
    opts = ((-2, 12), (-2, 3), (-1, 3), (0.5, 2.25), (1.5, 0.25))
    ok = [k for k, (m, r) in enumerate(opts, 1) if all(abs(x * x + b * x + c) < 1e-9 for x in (m + sqrt(r), m - sqrt(r)))]
    return ok[0] if len(ok) == 1 else None

