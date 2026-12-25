"""ข้อ 6 — A is 50(1 − b/a) laps ahead at the end, at least 17 and under 18: 0.64 < b/a ≤ 0.66, so 0.651.

``laps``, ``passes`` and the choices ``values`` (in thousandths) are printed. The answer lists the fitting choices. ``check`` counts the
moments when A is a whole lap ahead."""
from fractions import Fraction

PARAMS = {'laps': 50, 'passes': 17, 'values': (631, 640, 651, 661)}
ANSWER = (3,)
VARIANTS = [{'passes': 18}, {'passes': 16}, {'laps': 30, 'passes': 10}]


def solve(laps, passes, values):
    return tuple(i for i, v in enumerate(values, 1) if 1 - Fraction(passes + 1, laps) < Fraction(v, 1000) <= 1 - Fraction(passes, laps))


def check(laps, passes, values):
    out = []
    for i, v in enumerate(values, 1):
        b = Fraction(v, 1000)                             # laps in a unit of time; A runs 1
        if sum(k / (1 - b) <= laps for k in range(1, laps + 1)) == passes:
            out.append(i)
    return tuple(out)
