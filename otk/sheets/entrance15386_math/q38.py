"""ข้อ 38 — taking cosines leaves √(1 − x²) · √(2x − x²) = 0; of 0 and 1 only 1 fits.

``check`` looks for zeros of the difference over [0, 1]."""
from math import acos, asin, pi

PARAMS = {'sign': 1}                            # sin⁻¹x + sign · sin⁻¹(x − 1)
ANSWER = 1
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    # with − the cosine of the right side adds instead: only x = 0 and x = 1 make both sides π/2
    return 1 if sign > 0 else 2


def check(sign=1):
    n, found = 2000, 0
    v = [acos(x - x * x) - asin(x) - sign * asin(x - 1) for x in (k / n for k in range(n + 1))]
    assert abs(max(v)) <= 2 * pi
    for i in range(n + 1):
        if abs(v[i]) < 1e-9:
            found += 1
        elif i and v[i] * v[i - 1] < 0 and abs(v[i - 1]) >= 1e-9:
            found += 1
    return found
