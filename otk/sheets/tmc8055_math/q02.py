"""ข้อ 2 — √4 = 2, so the exponent is 2² = 4 and (√2)⁴ = 4 = 2², a square but not a fourth or eighth power.

``check`` works with floating numbers; base is the number under the first root."""
from math import isqrt

PARAMS = {'base': 2}
ANSWER = (2,)
VARIANTS = [{'base': 4}]


def solve(base=2):
    value = base ** 2                                       # (√base)⁴
    square = isqrt(value) ** 2 == value
    fourth = square and isqrt(isqrt(value)) ** 2 == isqrt(value)
    eighth = fourth and isqrt(isqrt(isqrt(value))) ** 2 == isqrt(isqrt(value))
    return tuple(k for k, yes in ((2, square), (4, fourth), (8, eighth)) if yes)


def check(base=2):
    value = (base ** 0.5) ** ((4 ** 0.5) ** (4 ** 0.5))
    return tuple(k for k in (2, 4, 8) if any(abs(n ** k - value) < 1e-9 for n in range(1, 50)))

