"""ข้อ 12 — a₂₇² − a₂₄² = 3d(a₂₇ + a₂₄) = 96, and a₂₈ + a₂₃ is the same sum, so the answer is 5d(…) = 160.

``check`` builds a sequence with difference 2."""
from fractions import Fraction

PARAMS = {'inner': (27, 24), 'outer': (28, 23), 'value': 96}
ANSWER = 160
VARIANTS = [{'value': 60}, {'outer': (29, 22)}, {'inner': (15, 11), 'outer': (18, 8)}]


def solve(inner=(27, 24), outer=(28, 23), value=96):
    assert sum(inner) == sum(outer)
    return Fraction(value * (outer[0] - outer[1]), inner[0] - inner[1])


def check(inner=(27, 24), outer=(28, 23), value=96):
    d, (i, j) = 2, inner
    low = (Fraction(value, d * (i - j)) - d * (i - j)) / 2       # a_j
    a = {n: low + (n - j) * d for n in range(1, 60)}
    assert a[i] ** 2 - a[j] ** 2 == value
    return a[outer[0]] ** 2 - a[outer[1]] ** 2
