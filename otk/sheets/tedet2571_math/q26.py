"""ข้อ 26 — PD/AD = 4/11, so PD = 8 and PC = PA = 14.

``check`` folds actual parallelograms and adjusts the slant until the area fits; b is the 22 cm."""
from fractions import Fraction

PARAMS = {'b': 22}
ANSWER = 14
VARIANTS = [{'b': 33}]


def solve(b=22):
    return b - Fraction(4, 11) * b


def check(b=22):
    h = b / 2                                    # C = 0, B = -b, A = -t + hi, D = A + b
    def cut(t):
        A = complex(-t, h)
        Bf = A * A / abs(A) ** 2 * -b              # B reflected in the line AC
        return Bf * (h / Bf.imag), A + b
    low, high = 0.5 * b, 1.2 * b
    for _ in range(100):
        t = (low + high) / 2
        P, D = cut(t)
        if abs(D - P) * h / 2 > b * h * 2 / 11:
            low = t
        else:
            high = t
    return round(abs(P), 9)

