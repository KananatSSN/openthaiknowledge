"""ข้อ 9 — y = x + 1 with both in A: x > 0 leaves only x = 1, y = 2. a + b = 3.

A is [−hi, −lo] ∪ [lo, hi] and ``d`` the difference. ``check`` tests quarters."""
from fractions import Fraction

PARAMS = {'lo': 1, 'hi': 2, 'd': 1}
ANSWER = 3
VARIANTS = [{'lo': 2, 'hi': 5, 'd': 3}, {'lo': 3, 'hi': 4}, {'lo': 2, 'hi': 3}]


def solve(lo, hi, d):
    assert hi - lo == d < 2 * lo                          # so that a and b are fixed
    return lo + hi


def check(lo, hi, d):
    A = [x for x in (Fraction(k, 4) for k in range(-40, 41)) if lo <= abs(x) <= hi]
    r = [(x, y) for x in A for y in A if x - y == -d]
    out = {x + y for x, _ in r for _, y in r if x > 0 and y > 0}
    return out.pop() if len(out) == 1 else None
