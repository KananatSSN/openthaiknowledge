"""ข้อ 11 — 4 hours at one train every 3⅓ minutes gives 240 ÷ 10/3 = 72 trains.

The answer is the trains. ``check`` counts departures from 16.00 up to but not including 20.00."""

from fractions import Fraction

PARAMS = {'mins': 240, 'gap': (10, 3)}
ANSWER = 72
VARIANTS = [{'gap': (5, 2)}, {'mins': 180}, {'gap': (4, 1)}]
NOTE = 'Counting departures at 16.00 and at 20.00 both would give 73, not a choice.'


def solve(mins=240, gap=(10, 3)):
    v = mins / Fraction(*gap)
    return int(v) if v.denominator == 1 else float(v)


def check(mins=240, gap=(10, 3)):
    t, n = Fraction(0), 0
    while t < mins:
        n += 1
        t += Fraction(*gap)
    return n
