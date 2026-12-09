"""ข้อ 25 — 2p + 292 = 3p − 146 gives 438 people and 1168 trees: 730 more trees than people.

The answer is trees − people. ``check`` tries numbers of people."""

from fractions import Fraction

PARAMS = {'a': 2, 'left': 292, 'b': 3, 'spare': 146}
ANSWER = 730
VARIANTS = [{'left': 100, 'spare': 50}, {'b': 4}, {'a': 1, 'b': 2}]


def solve(a=2, left=292, b=3, spare=146):
    p = Fraction(left + spare, b - a)
    trees = a * p + left
    v = trees - p
    return int(v) if v.denominator == 1 else float(v)


def check(a=2, left=292, b=3, spare=146):
    for p in range(1, 10 ** 6):
        if a * p + left == b * p - spare:
            return a * p + left - p
    return None
