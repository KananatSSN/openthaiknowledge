"""ข้อ 29 — 32 + … + 52 = 882, so the two missing numbers add to 77 and differ by 7: 35 and 42, product 1470.

The answer is the product. ``check`` tries every pair."""

from fractions import Fraction

PARAMS = {'lo': 32, 'hi': 52, 'got': 805, 'diff': 7}
ANSWER = 1470
VARIANTS = [{'got': 795}, {'diff': 3}, {'lo': 10, 'hi': 30, 'got': 380, 'diff': 9}]


def solve(lo=32, hi=52, got=805, diff=7):
    miss = (lo + hi) * (hi - lo + 1) // 2 - got
    a = Fraction(miss - diff, 2)
    v = a * (a + diff)
    return int(v) if v.denominator == 1 else None


def check(lo=32, hi=52, got=805, diff=7):
    total = sum(range(lo, hi + 1))
    out = {a * b for a in range(lo, hi + 1) for b in range(a + 1, hi + 1) if b - a == diff and total - a - b == got}
    return out.pop() if len(out) == 1 else None
