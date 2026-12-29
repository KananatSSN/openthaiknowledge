"""ข้อ 32 — quartiles of 7 numbers are the 2nd and 6th: (48 − a)/(48 + a) = 0.5 gives a = 16; the range gives b = 48.

``check`` tries whole a and b."""
from fractions import Fraction as F

PARAMS = {'x1': 12, 'mid': (25, 26, 42), 'x6': 48, 'coef': 0.5, 'span': 36}
ANSWER = 31
VARIANTS = [{'span': 43}, {'coef': 0.6}]


def solve(x1=12, mid=(25, 26, 42), x6=48, coef=0.5, span=36):
    a = x6 * (1 - coef) / (1 + coef)
    return (x1 + a + sum(mid) + x6 + x1 + span) / 7


def check(x1=12, mid=(25, 26, 42), x6=48, coef=0.5, span=36):
    for a in range(x1, mid[0] + 1):
        for b in range(x6, 200):
            data = sorted([x1, a, *mid, x6, b])
            q1, q3 = data[(7 + 1) // 4 - 1], data[3 * (7 + 1) // 4 - 1]
            if abs((q3 - q1) - coef * (q3 + q1)) < 1e-9 and data[-1] - data[0] == span:
                return F(sum(data), 7)
