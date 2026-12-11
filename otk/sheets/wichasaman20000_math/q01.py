"""ข้อ 1 — 49/100 < 50/99, so the bracket is 50/99 − 49/100, and the whole is 99/99 − 50/100 = 1/2.

The answer is |p − q| + r − s. ``check`` works in decimals."""

from fractions import Fraction as F

PARAMS = {'p': F(49, 100), 'q': F(50, 99), 'r': F(49, 99), 's': F(1, 100)}
ANSWER = F(1, 2)
VARIANTS = [{'s': F(3, 100)}, {'p': F(3, 5), 'q': F(1, 2)}, {'r': F(1, 3), 's': F(1, 7)}]


def solve(p=F(49, 100), q=F(50, 99), r=F(49, 99), s=F(1, 100)):
    return (q - p if q > p else p - q) + r - s


def check(p=F(49, 100), q=F(50, 99), r=F(49, 99), s=F(1, 100)):
    return abs(float(p) - float(q)) + float(r) - float(s)
