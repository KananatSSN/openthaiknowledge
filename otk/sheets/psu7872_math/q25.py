"""ข้อ 25 — 75 square wa = 300 m² (1 wa = 2 m); at 2 kg/m² that is 600 kg of fertiliser, 24% rock phosphate: 144 kg.

The answer is the phosphate in kg. ``check`` converts wa to metres first."""

from fractions import Fraction

PARAMS = {'wa2': 75, 'rate': 2, 'share': (24, 100)}
ANSWER = 144
VARIANTS = [{'wa2': 50}, {'rate': 3}, {'share': (8, 100)}]


def solve(wa2=75, rate=2, share=(24, 100)):
    v = Fraction(wa2 * 4 * rate * share[0], share[1])
    return int(v) if v.denominator == 1 else float(v)


def check(wa2=75, rate=2, share=(24, 100)):
    side = (wa2 ** 0.5) * 2
    v = side * side * rate * share[0] / share[1]
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
