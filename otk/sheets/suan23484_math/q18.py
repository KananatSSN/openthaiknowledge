"""ข้อ 18 — each tank holds 5,400 cm³; ½ + ¾ + 1 of it is 12,150 cm³, and the new tank holds 20,000: 7.85 L short.

The answer is the litres missing. ``check`` pours tank by tank."""

from fractions import Fraction

PARAMS = {'small': (15, 15, 24), 'fills': ((1, 2), (3, 4), (1, 1)), 'big': (25, 25, 32)}
ANSWER = 7.85
VARIANTS = [{'big': (25, 25, 40)}, {'fills': ((1, 2), (1, 4), (1, 1))}, {'small': (15, 15, 20)}]
TOL = 1e-9


def solve(small=(15, 15, 24), fills=((1, 2), (3, 4), (1, 1)), big=(25, 25, 32)):
    v1 = small[0] * small[1] * small[2]
    oil = v1 * sum(Fraction(*f) for f in fills)
    return float((big[0] * big[1] * big[2] - oil) / 1000)


def check(small=(15, 15, 24), fills=((1, 2), (3, 4), (1, 1)), big=(25, 25, 32)):
    v1 = small[0] * small[1] * small[2]
    oil = 0.0
    for a, b in fills:
        oil += v1 * a / b
    return round((big[0] * big[1] * big[2] - oil) / 1000, 9)
