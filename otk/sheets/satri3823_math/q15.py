"""ข้อ 15 — ADC is ¾ of ABC (45) and DEC is ⅓ of ADC: 15 cm².

The answer is DEC's area. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'area': 60, 'bd': (1, 4), 'ec': (1, 3)}
ANSWER = 15
VARIANTS = [{'area': 90}, {'bd': (1, 3)}, {'ec': (1, 4)}]


def solve(area=60, bd=(1, 4), ec=(1, 3)):
    v = area * (1 - Fraction(*bd)) * Fraction(*ec)
    return int(v) if v.denominator == 1 else float(v)


def check(area=60, bd=(1, 4), ec=(1, 3)):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    A, B, C = (2.0, 7.0), (0.0, 0.0), (9.0, 0.0)
    s = area / shoe([A, B, C])
    t = 1 - bd[0] / bd[1]
    D = (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]))
    u = 1 - ec[0] / ec[1]
    E = (A[0] + u * (C[0] - A[0]), A[1] + u * (C[1] - A[1]))
    v = shoe([D, E, C]) * s
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
