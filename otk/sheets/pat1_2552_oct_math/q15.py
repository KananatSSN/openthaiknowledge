"""ข้อ 15 — z² − 2z + 2 = 0 gives z = 1 + i. z⁴ = −4 and z̄² = −2i, so the value is −2i.

2 is ``k``, the constant after dividing by z. The answer is (real part, imaginary part). ``check`` uses polar form."""
import cmath
import math

PARAMS = {'k': 2}
ANSWER = (0, -2)
VARIANTS = [{'k': 5}, {'k': 10}, {'k': 3}]


def solve(k):
    z = complex(1, math.sqrt(k - 1))
    v = z ** 4 / z.conjugate() ** 2
    return v.real, v.imag


def check(k):
    r = math.sqrt(k)
    t = math.acos(1 / r)                                  # the roots add to 2
    z = cmath.rect(r, t)
    assert abs(z ** 3 - 2 * z * z + k * z) < 1e-9
    v = cmath.rect(r * r, 6 * t)
    return v.real, v.imag
