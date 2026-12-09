"""ข้อ 17 — adding pairs up from 0.2, 0.3, 0.2, 0.55, 0.8 gives B = 2.1, A = 2.25, C = 5.6: 9 − 7 + 84 = 86.

The answer is the expression. ``base`` is the bottom row in hundredths. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'base': (20, 30, 20, 55, 80)}
ANSWER = 86
VARIANTS = [{'base': (20, 30, 20, 55, 110)}, {'base': (50, 30, 20, 55, 80)}, {'base': (20, 60, 20, 25, 80)}]


def solve(base=(20, 30, 20, 55, 80)):
    row = [Fraction(x, 100) for x in base]
    rows = [row]
    while len(row) > 1:
        row = [a + b for a, b in zip(row, row[1:])]
        rows.append(row)
    C = rows[4][0]
    A = rows[3][0]
    B = rows[2][2]
    v = 4 * A - B / Fraction(3, 10) + 15 * C
    return int(v) if v.denominator == 1 else float(v)


def check(base=(20, 30, 20, 55, 80)):
    r = [x / 100 for x in base]
    r4 = [r[i] + r[i + 1] for i in range(4)]
    r3 = [r4[i] + r4[i + 1] for i in range(3)]
    r2 = [r3[i] + r3[i + 1] for i in range(2)]
    C = r2[0] + r2[1]
    v = 4 * r2[0] - r3[2] / 0.3 + 15 * C
    return int(round(v)) if abs(v - round(v)) < 1e-9 else round(v, 9)
