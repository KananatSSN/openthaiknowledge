"""ข้อ 1.11 — 257/226 = 1 + 31/226, 226/31 = 7 + 9/31, 31/9 = 3 + 4/9, 9/4 = 2 + 1/4: A + B + C + D = 7 + 3 + 2 + 4 = 16.

The answer is A + B + C + D. ``check`` searches whole A, B, C, D."""

from fractions import Fraction

PARAMS = {'p': 257, 'q': 226}
ANSWER = 16
VARIANTS = [{'p': 225, 'q': 157}, {'p': 241, 'q': 183}, {'p': 191, 'q': 156}]
NOTE = 'Variants are fractions whose continued fraction has four distinct terms after the leading 1.'


def solve(p=257, q=226):
    x = Fraction(p, q)
    terms = []
    while True:
        a = x.numerator // x.denominator
        terms.append(a)
        if x == a:
            break
        x = 1 / (x - a)
    if terms[-1] == 1 and len(terms) > 1:
        terms = terms[:-2] + [terms[-2] + 1]
    assert terms[0] == 1 and len(terms) == 5
    return sum(terms[1:])


def check(p=257, q=226):
    from itertools import product
    out = set()
    for A, B, C, D in product(range(1, 30), repeat=4):
        if len({A, B, C, D}) == 4 and 1 + 1 / (A + 1 / (B + 1 / (C + Fraction(1, D)))) == Fraction(p, q):
            out.add(A + B + C + D)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
