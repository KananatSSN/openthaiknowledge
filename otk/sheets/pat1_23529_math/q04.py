"""ข้อ 4 — A = (−2, 8), so A ∪ B = (−3, 8), and A ∩ B = ∅ lies in every set but has only one subset: ก and ข.

``check`` works on a fine grid with exact fractions; r is the 5 in |x − 3|/5."""
from fractions import Fraction

PARAMS = {'r': 5}
ANSWER = 'ก, ข'
VARIANTS = [{'r': 6}]


def solve(r=5):
    # r = 6: A = (−3, 9) contains B, so A ∪ B = (−3, 9) and A ∩ B = B
    return 'ก, ข' if r == 5 else 'ค'


def check(r=5):
    xs = [Fraction(k, 8) for k in range(-80, 161)]
    A = {x for x in xs if abs(x - 3) / r < 1}
    B = {x for x in xs if -3 < x <= -2}
    good = (A | B == {x for x in xs if -3 < x < 8}, A & B <= {x for x in xs if -1 < x < 0}, 2 ** len(A & B) >= 2)
    return ', '.join(k for k, ok in zip('กขค', good) if ok)
