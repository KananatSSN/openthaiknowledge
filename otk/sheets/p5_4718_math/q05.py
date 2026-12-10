"""ข้อ 5 — 15 2/3 − 5 5/6 − 4 = 5 5/6 = 35/6 kg (option 1).

Each amount is (whole, numerator, denominator); the signs say which are added and which taken away. The answer is the result in lowest terms as (numerator, denominator), or a whole number. ``check`` works over a common denominator found by searching multiples, in integers."""

from fractions import Fraction

PARAMS = {'terms': [(15, 2, 3), (5, 5, 6), (4, 0, 1)], 'signs': [1, -1, -1]}
ANSWER = (35, 6)
VARIANTS = [{'terms': [(15, 2, 3), (5, 5, 6), (3, 0, 1)]}, {'terms': [(12, 1, 4), (3, 2, 3), (4, 0, 1)]}, {'terms': [(20, 1, 2), (6, 3, 5), (7, 0, 1)]}]


def solve(terms=[(15, 2, 3), (5, 5, 6), (4, 0, 1)], signs=[1, -1, -1]):
    v = sum(s * (w + Fraction(a, b)) for s, (w, a, b) in zip(signs, terms))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(terms=[(15, 2, 3), (5, 5, 6), (4, 0, 1)], signs=[1, -1, -1]):
    d = 1
    while any(d % b for _, _, b in terms):
        d += 1
    p = sum(s * (w * b + a) * (d // b) for s, (w, a, b) in zip(signs, terms))
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
