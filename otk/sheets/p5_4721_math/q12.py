"""ข้อ 12 — 12.5% of 458,000 baht is 57,250 baht a month (option 3).

The answer is p% of the price. ``check`` adds up the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'base': 458000, 'p': 12.5}
ANSWER = 57250
VARIANTS = [{'p': 10.5}, {'base': 520000}, {'base': 384000, 'p': 7.5}]


def solve(base=458000, p=12.5):
    v = base * Fraction(str(p)) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(base=458000, p=12.5):
    v = Fraction(0)
    for _ in range(round(p * 100)):
        v += Fraction(base, 10000)
    return int(v) if v.denominator == 1 else float(v)
