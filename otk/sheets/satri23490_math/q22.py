"""ข้อ 22 — A doubles B's and C's money; C ends with 120, so had 60, and A had 60 + 135 = 195; A ends with 30 after giving 60 to C and
105 to B, who ends with 210.

The answer is B's final money. ``check`` tries B's starting money."""

from fractions import Fraction

PARAMS = {'more': 135, 'a_end': 30, 'c_end': 120}
ANSWER = 210
VARIANTS = [{'a_end': 45}, {'c_end': 100}, {'more': 150, 'a_end': 20}]


def solve(more=135, a_end=30, c_end=120):
    c0 = Fraction(c_end, 2)
    a0 = c0 + more
    b0 = a0 - c0 - a_end
    v = 2 * b0
    return int(v) if v.denominator == 1 else float(v)


def check(more=135, a_end=30, c_end=120):
    c0 = c_end / 2
    for b0 in range(0, 10 ** 4):
        a0 = c0 + more
        if a0 - b0 - c0 == a_end:
            return 2 * b0
    return None
