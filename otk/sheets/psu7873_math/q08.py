"""ข้อ 8 — two hours at r and one at r + 25 add 175: r = 50, so until 21:00 the pay is 350 + 2·50 + 3·75 = 675 baht.

The answer is the pay. ``check`` tries hourly rates."""

from fractions import Fraction

PARAMS = {'base': 350, 'extra': 25, 'pay1': 525, 'end1': 19, 'end2': 21}
ANSWER = 675
VARIANTS = [{'pay1': 555}, {'end2': 20}, {'extra': 10}]


def solve(base=350, extra=25, pay1=525, end1=19, end2=21):
    r = Fraction(pay1 - base - extra * (end1 - 18), 2 + (end1 - 18))
    v = base + 2 * r + (end2 - 18) * (r + extra)
    return int(v) if v.denominator == 1 else float(v)


def check(base=350, extra=25, pay1=525, end1=19, end2=21):
    pay = lambda r, end: base + r * min(2, end - 16) + max(0, end - 18) * (r + extra)
    for k in range(0, 4000):
        r = Fraction(k, 4)
        if pay(r, end1) == pay1:
            v = pay(r, end2)
            return int(v) if v.denominator == 1 else float(v)
    return None
