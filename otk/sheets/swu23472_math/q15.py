"""ข้อ 15 — with c tickets at 100: c/3 at 300 and c/12 at 600, worth 250c = 384000, so c = 1536 and 1536 + 512 + 128 = 2176 tickets.

The answer is the tickets. ``check`` tries counts."""

from fractions import Fraction

PARAMS = {'total': 384000, 'r1': (1, 4), 'r2': (1, 3)}
ANSWER = 2176
VARIANTS = [{'total': 192000}, {'r1': (1, 2), 'total': 360000}, {'r2': (1, 2), 'total': 156000}]


def solve(total=384000, r1=(1, 4), r2=(1, 3)):
    a = Fraction(*r2)
    b = a * Fraction(*r1)
    c = total / (100 + 300 * a + 600 * b)
    v = c * (1 + a + b)
    return int(v) if v.denominator == 1 else float(v)


def check(total=384000, r1=(1, 4), r2=(1, 3)):
    for c in range(1, 10 ** 5):
        m = Fraction(c * r2[0], r2[1])
        h = m * r1[0] / r1[1]
        if m.denominator == 1 and h.denominator == 1 and 100 * c + 300 * m + 600 * h == total:
            return int(c + m + h)
    return None
