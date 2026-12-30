"""ข้อ 69 — With a ± d, a ± 3d: a = 11 and (121 − 9d²)/(121 − d²) = 5/14 gives d² = 9: 2 · 8 · 14 · 20 = 4480.

``check`` searches the first term and the difference; s is the sum."""
from fractions import Fraction

PARAMS = {'s': 44}
ANSWER = 4480
VARIANTS = [{'s': 88}]


def solve(s=44):
    a = Fraction(s, 4)
    d2 = 9 * a * a / 121
    return (a * a - d2) * (a * a - 9 * d2)


def check(s=44):
    for first in range(1, s):
        for d in range(0, s):
            t = [first + k * d for k in range(4)]
            if sum(t) == s and 14 * t[0] * t[3] == 5 * t[1] * t[2]:
                return t[0] * t[1] * t[2] * t[3]
    raise ValueError('no sequence')
