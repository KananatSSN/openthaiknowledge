"""ข้อ 28 — A holds as many mangoes as pineapples (k each); B holds 1.5k mangoes and k pineapples: 1030/2.5.

``check`` searches the numbers of fruits; w is the 580."""
from fractions import Fraction

PARAMS = {'w': 580}
ANSWER = 412
VARIANTS = [{'w': 560}]


def solve(w=580):
    k = Fraction(600 - 590, 590 - 580) if w == 580 else Fraction(600 - 590, 590 - w)
    return (300 * Fraction(3, 2) + w * k) / (Fraction(3, 2) + k)


def check(w=580):
    out = set()
    for a in range(1, 13):
        for b in range(1, 13):
            if (270 * a + 600 * b) != 435 * (a + b):
                continue
            for c in range(1, 40):
                if 270 * a + 300 * c != 288 * (a + c):
                    continue
                for d in range(1, 40):
                    if 600 * b + w * d == 590 * (b + d):
                        out.add(Fraction(300 * c + w * d, c + d))
    return out.pop() if len(out) == 1 else None

