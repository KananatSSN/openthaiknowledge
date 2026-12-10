"""ข้อ 2 — 45/37 = 1 + 8/37, 37/8 = 4 + 5/8, 8/5 = 1 + 3/5: A = 1, B = 4, C = 1 and A + B − C = 4.

The answer is A + B − C. ``tail`` is the last fraction (3/5). ``check`` searches whole A, B, C."""

from fractions import Fraction

PARAMS = {'p': 45, 'q': 37, 'tail': (3, 5)}
ANSWER = 4
VARIANTS = [{'p': 59, 'q': 41}, {'p': 66, 'q': 29}, {'p': 83, 'q': 70}]
NOTE = 'Variants are built so the continued fraction ends in the same tail.'


def solve(p=45, q=37, tail=(3, 5)):
    x = Fraction(p, q)
    A = x.numerator // x.denominator
    x = 1 / (x - A)
    B = x.numerator // x.denominator
    x = 1 / (x - B)
    C = x.numerator // x.denominator
    assert x - C == Fraction(*tail)
    return A + B - C


def check(p=45, q=37, tail=(3, 5)):
    out = set()
    for A in range(0, 10):
        for B in range(1, 30):
            for C in range(1, 30):
                if A + 1 / (B + 1 / (C + Fraction(*tail))) == Fraction(p, q):
                    out.add(A + B - C)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
