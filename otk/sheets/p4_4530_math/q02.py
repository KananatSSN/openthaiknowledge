"""ข้อ 2 — 3/5 − 8/15 = 1/15 rai (option 1).

Each amount is (whole, numerator, denominator); the signs say which are added and which taken away. The answer is the result in lowest terms as (numerator, denominator), or a whole number. ``check`` works over a common denominator found by searching multiples, in integers."""

from fractions import Fraction

PARAMS = {'terms': [(0, 3, 5), (0, 8, 15)], 'signs': [1, -1]}
ANSWER = (1, 15)
VARIANTS = [{'terms': [(0, 4, 5), (0, 8, 15)]}, {'terms': [(0, 3, 5), (0, 4, 15)]}, {'terms': [(0, 5, 6), (0, 7, 12)]}]


def solve(terms=[(0, 3, 5), (0, 8, 15)], signs=[1, -1]):
    v = sum(s * (w + Fraction(a, b)) for s, (w, a, b) in zip(signs, terms))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(terms=[(0, 3, 5), (0, 8, 15)], signs=[1, -1]):
    d = 1
    while any(d % b for _, _, b in terms):
        d += 1
    p = sum(s * (w * b + a) * (d // b) for s, (w, a, b) in zip(signs, terms))
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
