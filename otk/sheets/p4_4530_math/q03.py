"""ข้อ 3 — 9/13 − 3/13 = 6/13 m (option 2).

Each amount is (whole, numerator, denominator); the signs say which are added and which taken away. The answer is the result in lowest terms as (numerator, denominator), or a whole number. ``check`` works over a common denominator found by searching multiples, in integers."""

from fractions import Fraction

PARAMS = {'terms': [(0, 9, 13), (0, 3, 13)], 'signs': [1, -1]}
ANSWER = (6, 13)
VARIANTS = [{'terms': [(0, 11, 13), (0, 3, 13)]}, {'terms': [(0, 9, 13), (0, 5, 13)]}, {'terms': [(0, 8, 11), (0, 2, 11)]}]


def solve(terms=[(0, 9, 13), (0, 3, 13)], signs=[1, -1]):
    v = sum(s * (w + Fraction(a, b)) for s, (w, a, b) in zip(signs, terms))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(terms=[(0, 9, 13), (0, 3, 13)], signs=[1, -1]):
    d = 1
    while any(d % b for _, _, b in terms):
        d += 1
    p = sum(s * (w * b + a) * (d // b) for s, (w, a, b) in zip(signs, terms))
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
