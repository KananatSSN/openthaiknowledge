"""ข้อ 10 — for 0 < x < 2 the bottom |x − 1| − 1 is negative, so x fails exactly when px − q > 0; x = 2 makes the bottom 0 and fails too.

``check`` tests fine fractions one at a time."""
from fractions import Fraction as F

PARAMS = {'p': 3, 'q': 2}
ANSWER = '(2/3, 2]'
VARIANTS = [{'q': 4}, {'p': 2, 'q': 1}]


def solve(p=3, q=2):
    return f'({F(q, p)}, 2]'


def check(p=3, q=2):
    step, out = F(1, 60 * p), []
    for i in range(1, 60 * p * 4):
        x = i * step
        bottom = abs(x - 1) - 1
        if bottom == 0 or (p * x - q) / bottom < 0:
            out.append(x)
    assert out == [out[0] + i * step for i in range(len(out))]
    first = out[0] - step                           # first is in S, everything after it is not
    return f'({first}, {out[-1]}]'
