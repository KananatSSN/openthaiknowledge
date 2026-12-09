"""ข้อ 3 — the first pattern multiplies by 2, 3, 4, 5, 6 (A = 6.6, B = 792); the second halves (C = 1.2, D = 0.15):
66 + 396 + 120 − 150 = 432.

The answer is the expression. Values are in tenths (and hundredths for the second pattern's start). ``check`` extends the patterns
term by term from their printed terms."""

from fractions import Fraction

PARAMS = {'p1': (11, 22), 'p2': (48, 24)}
ANSWER = 432
VARIANTS = [{'p1': (12, 24)}, {'p2': (64, 32)}, {'p1': (5, 10), 'p2': (32, 16)}]


def solve(p1=(11, 22), p2=(48, 24)):
    a0 = Fraction(p1[0], 10)
    A, B = a0 * 2 * 3, a0 * 720
    c0 = Fraction(p2[0], 10)
    C, D = c0 / 4, c0 / 32
    v = 10 * A + B / 2 + 100 * C - 1000 * D
    return int(v) if v.denominator == 1 else float(v)


def check(p1=(11, 22), p2=(48, 24)):
    s1 = [Fraction(p1[0], 10), Fraction(p1[1], 10)]
    k = s1[1] / s1[0]
    while len(s1) < 6:
        k += 1
        s1.append(s1[-1] * k)
    s2 = [Fraction(p2[0], 10), Fraction(p2[1], 10)]
    while len(s2) < 6:
        s2.append(s2[-1] * s2[1] / s2[0])
    v = 10 * s1[2] + s1[5] / 2 + 100 * s2[2] - 1000 * s2[5]
    return int(v) if v.denominator == 1 else float(v)
