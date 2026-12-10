"""ข้อ 1.3 — 75 + 82 + 78 + s + 1.5s ≥ 400 gives s ≥ 66; 1.5s ≤ 100 gives s ≤ 66, and 1.5·66 = 99 is whole: s = 66.

The answer is the 4th score for earlier scores, target mean T and factor 3/2. ``check`` tries every score."""

from fractions import Fraction

PARAMS = {'scores': (75, 82, 78), 'T': 80, 'full': 100}
ANSWER = 66
VARIANTS = [{'scores': (75, 82, 80)}, {'scores': (76, 82, 80)}, {'scores': (70, 85, 82)}]
NOTE = 'Variants keep exactly one admissible score.'


def solve(scores=(75, 82, 78), T=80, full=100):
    import math
    lo = math.ceil(Fraction(5 * T - sum(scores)) / Fraction(5, 2))
    hi = math.floor(Fraction(full) / Fraction(3, 2))
    ok = [s for s in range(lo, hi + 1) if s % 2 == 0]
    assert len(ok) == 1
    return ok[0]


def check(scores=(75, 82, 78), T=80, full=100):
    ok = [s for s in range(0, full + 1) if (3 * s) % 2 == 0 and 3 * s // 2 <= full
          and sum(scores) + s + 3 * s // 2 >= 5 * T]
    return ok[0] if len(ok) == 1 else None
