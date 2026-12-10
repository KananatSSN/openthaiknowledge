"""ข้อ 20 — ADE is ½ × (5/8)AB × BC = 5/16 of 240 = 75 and EBF is ½ × (3/8)AB × (2/5)BC = 3/40 of 240 = 18: 57 more.

The answer is the difference. ``check`` uses the shoelace formula on a 20 × 12 rectangle."""

from fractions import Fraction

PARAMS = {'area': 240, 'ae': (5, 3), 'bf': (2, 3)}
ANSWER = 57
VARIANTS = [{'area': 480}, {'ae': (3, 5)}, {'bf': (1, 3)}]


def solve(area=240, ae=(5, 3), bf=(2, 3)):
    e = Fraction(ae[0], sum(ae))
    f = Fraction(bf[0], sum(bf))
    v = area * (e / 2 - (1 - e) * f / 2)
    return int(v) if v.denominator == 1 else float(v)


def check(area=240, ae=(5, 3), bf=(2, 3)):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    w, h = 20.0, area / 20
    A, B, D = (0, 0), (w, 0), (0, h)
    E = (w * ae[0] / sum(ae), 0)
    Fp = (w, h * bf[0] / sum(bf))
    v = shoe([A, D, E]) - shoe([E, B, Fp])
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
