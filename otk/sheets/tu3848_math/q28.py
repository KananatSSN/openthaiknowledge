"""ข้อ 28 — with p = 2√13, q = √73, r = √97: ΣA² = 3Σp² − 2Σpq and (A + B + C)² = Σp² + 2Σpq, so the value is 2Σp² = 2(52 + 73 + 97)
= 444.

The answer is the value. Square roots are given by their squares. ``check`` uses floats."""

PARAMS = {'sq': (52, 73, 97)}
ANSWER = 444
VARIANTS = [{'sq': (1, 2, 3)}, {'sq': (10, 20, 30)}, {'sq': (52, 73, 100)}]
TOL = 1e-6


def solve(sq=(52, 73, 97)):
    return 2 * sum(sq)


def check(sq=(52, 73, 97)):
    import math
    p, q, r = (math.sqrt(x) for x in sq)
    A, B, C = p + q - r, q + r - p, r + p - q
    v = A * A + B * B + C * C + A * B + B * C + C * A
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
