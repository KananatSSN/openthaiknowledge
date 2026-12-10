"""ข้อ 23 — x = 27/24 = 1.125; the least y > 0 making x + y whole is 0.875 and the least z > 0 making x − z a counting number is
0.125: x + 2y + 3z = 3.25.

The answer is the value. ``check`` steps through 1/24ths."""

from fractions import Fraction

PARAMS = {'dens': (2, 4, 6, 8, 12)}
ANSWER = 3.25
VARIANTS = [{'dens': (2, 3, 4)}, {'dens': (2, 3, 5)}, {'dens': (2, 4, 6, 8)}]
TOL = 1e-12


def solve(dens=(2, 4, 6, 8, 12)):
    import math
    x = sum(Fraction(1, d) for d in dens)
    assert x.denominator != 1
    y = math.ceil(x) - x
    z = x - math.floor(x) if math.floor(x) >= 1 else None
    assert z is not None
    return float(x + 2 * y + 3 * z)


def check(dens=(2, 4, 6, 8, 12)):
    import math
    L = math.lcm(*dens)
    xn = sum(L // d for d in dens)
    y = next(k for k in range(1, 10 * L) if (xn + k) % L == 0)
    z = next(k for k in range(1, xn) if (xn - k) % L == 0 and (xn - k) // L >= 1)
    return (xn + 2 * y + 3 * z) / L
