"""ข้อ 20 — AB = BA forces b = 0 and d = a + c, so a + b + c − d = 0: choice 5.

The answer lists the choices (signs of a, b, c, d) true for every B that commutes with A. ``solve`` uses B = sI + tA;
``check`` runs through all B with entries −3 to 3."""
from itertools import product

SIGNS = ((1, 1, 1, 1), (-1, 1, 1, 1), (1, -1, 1, 1), (1, 1, -1, 1), (1, 1, 1, -1))
PARAMS = {'A': ((2, 0), (-1, 1))}
ANSWER = (5,)
VARIANTS = [{'A': ((1, 0), (-1, 2))}, {'A': ((2, 1), (0, 1))}, {'A': ((2, -1), (0, 1))}]


def solve(A):
    flat = (*A[0], *A[1])
    return tuple(i for i, s in enumerate(SIGNS, 1) if s[0] + s[3] == 0 and sum(x * y for x, y in zip(s, flat)) == 0)


def check(A):
    (p, q), (r, s) = A
    good = [(a, b, c, d) for a, b, c, d in product(range(-3, 4), repeat=4)
            if (p * a + q * c, p * b + q * d, r * a + s * c, r * b + s * d)
            == (a * p + b * r, a * q + b * s, c * p + d * r, c * q + d * s)]
    return tuple(i for i, t in enumerate(SIGNS, 1) if all(sum(x * y for x, y in zip(t, B)) == 0 for B in good))
