"""ข้อ 5 — the net rate is 1/20 + 1/30 − 1/60 = 1/15 a minute, so the missing ⅔ fills in 10 minutes.

The answer is the minutes. ``check`` fills second by second."""

from fractions import Fraction

PARAMS = {'ins': (20, 30), 'out': 60, 'have': (1, 3)}
ANSWER = 10
VARIANTS = [{'have': (1, 2)}, {'out': 30}, {'ins': (15, 30)}]
TOL = 1e-6


def solve(ins=(20, 30), out=60, have=(1, 3)):
    rate = sum(Fraction(1, t) for t in ins) - Fraction(1, out)
    v = (1 - Fraction(*have)) / rate
    return int(v) if v.denominator == 1 else float(v)


def check(ins=(20, 30), out=60, have=(1, 3)):
    rate = (sum(1 / t for t in ins) - 1 / out) / 60
    f, s = have[0] / have[1], 0
    while f < 1 - 1e-9:
        f += rate
        s += 1
    v = s / 60
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
