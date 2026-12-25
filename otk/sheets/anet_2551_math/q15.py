"""ข้อ 15 — 2a − 5b = 7 and a + 15b = −14 give a = 1, b = −1: B(2, 1, −1), C(1, −3, 2). The base is √75 and |OA| = √75: the volume is 75.

``sin2``, ``product2``, ``base2`` and ``volume`` are the claims, the first three squared. The answer lists the true ones. ``check`` searches a
and b and uses the cross product."""
from fractions import Fraction

PARAMS = {'sin2': Fraction(25, 63), 'product2': 21, 'base2': Fraction(75, 4), 'volume': 75}
ANSWER = (4,)
VARIANTS = [{'base2': 75}, {'product2': 84}, {'sin2': Fraction(25, 28), 'volume': 25}]


def solve(sin2, product2, base2, volume):
    B, C = (2, 1, -1), (1, -3, 2)
    bb, cc, bc = (sum(p * q for p, q in zip(u, v)) for u, v in ((B, B), (C, C), (B, C)))
    area = bb * cc - bc * bc
    right = (sin2 == Fraction(area, bb * cc), product2 == bb * cc, base2 == area, volume ** 2 == 75 * area)
    return tuple(i for i, r in enumerate(right, 1) if r)


def check(sin2, product2, base2, volume):
    A = (1, 5, 7)
    dot = lambda u, v: sum(p * q for p, q in zip(u, v))
    found = [((2 * a, -b, -1), (a, 3 * b, 2)) for a in range(-20, 21) for b in range(-20, 21)
             if dot(A, (2 * a, -b, -1)) == 0 == dot(A, (a, 3 * b, 2))]
    if len(found) != 1:
        return None
    B, C = found[0]
    n = (B[1] * C[2] - B[2] * C[1], B[2] * C[0] - B[0] * C[2], B[0] * C[1] - B[1] * C[0])
    sizes = dot(B, B) * dot(C, C)
    right = (sin2 * sizes == dot(n, n), product2 == sizes, base2 == dot(n, n), volume == abs(dot(A, n)))
    return tuple(i for i, r in enumerate(right, 1) if r)
