"""ข้อ 4 — A = [−2/3, 4]: for x < 0, 5 − 3x ≤ 7; then 0 to 5/2, 5 − x ≤ 7; then 3x ≤ 12. B = (−4, 4). A ∩ B = [−2/3, 4) is not inside [1, 4),
and A − B = {4} is finite: only ข.

7 is ``k``, 12 is ``m`` and the left end 1 of ก is ``left``. ``check`` tests twelfths."""
from fractions import Fraction

PARAMS = {'k': 7, 'm': 12, 'left': 1}
ANSWER = 'ข'
VARIANTS = [{'left': Fraction(-2, 3)}, {'left': -1, 'm': 6}, {'m': 2}]


def solve(k, m, left):
    lo, hi = Fraction(5 - k, 3), Fraction(5 + k, 3)      # k ≥ 5
    b = next(Fraction(t) for t in range(1, 100) if t * t - t == m)
    first = left <= max(lo, -b) and min(hi, b) <= 4
    return ('ก' if first else '') + ('ข' if hi <= b and lo >= -b else '') or 'ไม่มี'


def check(k, m, left):
    xs = [Fraction(j, 12) for j in range(-240, 241)]
    A = [x for x in xs if abs(2 * x - 5) + abs(x) <= k]
    both = [x for x in A if x * x < m + abs(x)]
    rest = [x for x in A if not x * x < m + abs(x)]
    finite = not any(b - a == Fraction(1, 12) for a, b in zip(rest, rest[1:]))
    first = all(left <= x < 4 for x in both)
    return ('ก' if first else '') + ('ข' if finite else '') or 'ไม่มี'
