"""ข้อ 5 — ก multiplies two inequalities of positives; ข has a positive left and a negative right side; ค adds s < t and −1/a < −1/b.

``swap`` turns the first inequality into a > b. The answer lists the statements that always hold.
``check`` tries numbers."""
from fractions import Fraction

PARAMS = {'swap': False}
ANSWER = 'ก, ค'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    # with a > b, neither product nor sum of the two inequalities is settled
    return 'ไม่มี' if swap else 'ก, ค'


def check(swap=False):
    left = ['ก', 'ข', 'ค']
    values = [Fraction(n, 3) for n in range(1, 10)]
    for a in values:
        for b in values:
            if not (a > b if swap else a < b):
                continue
            for s in values:
                for t in values:
                    if s < t:
                        true = {'ก': a * s < b * t, 'ข': a / (t - s) < b / (s - t), 'ค': s - 1 / a < t - 1 / b}
                        left = [k for k in left if true[k]]
    return ', '.join(left) or 'ไม่มี'
