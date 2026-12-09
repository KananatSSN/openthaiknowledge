"""ข้อ 11 — 300 glasses of 250 mL make 75 L in 50 parts; pineapple (15) less passion fruit (5) is 10 parts: 15 L.

The answer is the difference in litres. ``check`` mixes glass by glass."""

from fractions import Fraction

PARAMS = {'parts': (20, 15, 6, 5, 4), 'glasses': 300, 'ml': 250, 'pair': (1, 3)}
ANSWER = 15
VARIANTS = [{'glasses': 100}, {'pair': (0, 4)}, {'ml': 200}]


def solve(parts=(20, 15, 6, 5, 4), glasses=300, ml=250, pair=(1, 3)):
    v = Fraction(glasses * ml, 1000) * (parts[pair[0]] - parts[pair[1]]) / sum(parts)
    return int(v) if v.denominator == 1 else float(v)


def check(parts=(20, 15, 6, 5, 4), glasses=300, ml=250, pair=(1, 3)):
    a = b = Fraction(0)
    for _ in range(glasses):
        a += Fraction(ml * parts[pair[0]], sum(parts))
        b += Fraction(ml * parts[pair[1]], sum(parts))
    v = (a - b) / 1000
    return int(v) if v.denominator == 1 else float(v)
