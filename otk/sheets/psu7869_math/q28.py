"""ข้อ 28 — A = 3k, B = 5k and (3k + 4)/(5k + 5) = 2/3 give k = 2: A + B = 16 (10/15 = 2/3).

The answer is A + B. ``check`` tries every k."""

from fractions import Fraction

PARAMS = {'r1': (3, 5), 'add': (4, 5), 'r2': (2, 3)}
ANSWER = 16
VARIANTS = [{'add': (1, 1)}, {'r2': (5, 8)}, {'r1': (1, 2), 'add': (2, 1), 'r2': (3, 4)}]


def solve(r1=(3, 5), add=(4, 5), r2=(2, 3)):
    p, q = r1
    a, b = add
    s, t = r2
    k = Fraction(s * b - t * a, t * p - s * q)
    return int((p + q) * k) if k.denominator == 1 and k > 0 else None


def check(r1=(3, 5), add=(4, 5), r2=(2, 3)):
    for k in range(1, 1000):
        A, B = r1[0] * k, r1[1] * k
        if Fraction(A + add[0], B + add[1]) == Fraction(*r2):
            return A + B
    return None
