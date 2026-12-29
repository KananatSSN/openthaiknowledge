"""ข้อ 3 — f(9) = f(7) + 4f(5) = 5f(5) + 4f(3) gives f(5) = 33; going down, f(1) = 7 and f(−1) = −1/2. The key has 4, which the printed rule does not give.

``check`` runs the rule upwards from unknown f(−1), f(1) and solves for them."""
from fractions import Fraction

PARAMS = {'f9': 185}
ANSWER = 32.5
VARIANTS = [{'f9': 205}]


def solve(f9=185):
    f3 = 5
    f5 = Fraction(f9 - 4 * f3, 5)
    f1 = (f5 - f3) / 4
    return float((f3 - f1) / 4 + f5)


def check(f9=185):
    v = {-1: (1, 0), 1: (0, 1)}                 # coefficients of f(−1) and f(1)
    for n in (1, 3, 5, 7):
        v[n + 2] = tuple(v[n][i] + 4 * v[n - 2][i] for i in (0, 1))
    (a, b), (c, d) = v[3], v[9]
    det = a * d - b * c
    p, q = Fraction(5 * d - b * f9, det), Fraction(a * f9 - 5 * c, det)
    return float(p + v[5][0] * p + v[5][1] * q)
