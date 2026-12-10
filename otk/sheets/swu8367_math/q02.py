"""ข้อ 2 — pouring out 4/5 of the 75% leaves 15%, so 85% of the glass is empty.

The answer is the empty percentage. ``check`` uses a 1000 mL glass."""

from fractions import Fraction

PARAMS = {'full': 75, 'out': (4, 5)}
ANSWER = 85
VARIANTS = [{'out': (1, 3)}, {'full': 60}, {'full': 90, 'out': (2, 3)}]


def solve(full=75, out=(4, 5)):
    v = 100 - full * (1 - Fraction(*out))
    return int(v) if v.denominator == 1 else float(v)


def check(full=75, out=(4, 5)):
    w = 1000 * full / 100
    w -= w * out[0] / out[1]
    v = 100 * (1000 - w) / 1000
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
