"""ชุดเสริม ข้อ 6 — 304/257 = 1 + 47/257, 257/47 = 5 + 22/47, 47/22 = 2 + 3/22, 22/3 = 7 + 1/3: (5 − 2)² + 7² = 58 (option 3).

The answer is (A − B)² + C². ``check`` searches A, B, C."""

from fractions import Fraction

PARAMS = {'p': 304, 'q': 257}
ANSWER = 58
VARIANTS = [{'p': 257, 'q': 210}, {'p': 159, 'q': 121}, {'p': 125, 'q': 109}]
NOTE = 'Variants keep the expansion ending in + 1/3.'


def solve(p=304, q=257):
    x = Fraction(p, q) - 1
    terms = []
    for _ in range(3):
        x = 1 / x
        a = x.numerator // x.denominator
        terms.append(a)
        x -= a
    assert x == Fraction(1, 3)
    A, B, C = terms
    return (A - B) ** 2 + C * C


def check(p=304, q=257):
    out = set()
    for A in range(1, 40):
        for B in range(1, 40):
            for C in range(1, 40):
                if 1 + 1 / (A + 1 / (B + 1 / (C + Fraction(1, 3)))) == Fraction(p, q):
                    out.add((A - B) ** 2 + C * C)
    return out.pop() if len(out) == 1 else (tuple(sorted(out)) if out else None)
