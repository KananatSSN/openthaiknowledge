"""ข้อ 15 — g = 2f + 3 < −13 means f < −8: for x < −2, x − 5 < −8 gives x < −3; for x ≥ −2, x + 3 < −8 gives x < −11, none. So
m = −4 and |m| = 4.

The answer is |m|. ``check`` tries the integers."""

from fractions import Fraction

PARAMS = {'bound': -13}
ANSWER = 4
VARIANTS = [{'bound': -20}, {'bound': -9}, {'bound': -30}]


def solve(bound=-13):
    import math
    t = Fraction(bound - 3, 2)                          # f(m) < t
    c = [min(math.ceil(t + 5) - 1, -3)]                # m − 5 < t, m < −2
    if math.ceil(t - 3) - 1 >= -2:
        c.append(math.ceil(t - 3) - 1)                 # m + 3 < t, m ≥ −2
    return abs(max(c))


def check(bound=-13):
    f = lambda x: x - 5 if x < -2 else x + 3
    return abs(max(m for m in range(-1000, 1000) if 2 * f(m) + 3 < bound))
