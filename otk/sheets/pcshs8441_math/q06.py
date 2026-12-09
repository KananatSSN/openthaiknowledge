"""ข้อ 6 — Mata gets 7/15 and Masha 14/45 of the land; the 7/45 difference is 21 rai, so the land is 135 rai and they hold 105.

The answer is their total. ``check`` tries land sizes."""

from fractions import Fraction

PARAMS = {'f': (7, 15), 'k': (2, 3), 'diff': 21}
ANSWER = 105
VARIANTS = [{'diff': 35}, {'k': (1, 3), 'diff': 28}, {'f': (2, 5), 'k': (1, 2), 'diff': 20}]


def solve(f=(7, 15), k=(2, 3), diff=21):
    a = Fraction(*f)
    b = a * Fraction(*k)
    total = diff / (a - b)
    v = (a + b) * total
    return int(v) if v.denominator == 1 else float(v)


def check(f=(7, 15), k=(2, 3), diff=21):
    for land in range(1, 10 ** 5):
        a = Fraction(f[0] * land, f[1])
        b = a * k[0] / k[1]
        if a - b == diff:
            v = a + b
            return int(v) if v.denominator == 1 else float(v)
    return None
