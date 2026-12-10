"""ข้อ 6 — 43 1/6 − 2 1/7 = 41 1/42 = 1723/42 kg (option 4). The answer is the value of that number sentence.

Each amount is (whole, numerator, denominator); the signs say which are added and which taken away. The answer is the result in lowest terms as (numerator, denominator), or a whole number. ``check`` works over a common denominator found by searching multiples, in integers."""

from fractions import Fraction

PARAMS = {'terms': [(43, 1, 6), (2, 1, 7)], 'signs': [1, -1]}
ANSWER = (1723, 42)
VARIANTS = [{'terms': [(43, 1, 6), (3, 2, 7)]}, {'terms': [(38, 5, 6), (2, 1, 7)]}, {'terms': [(29, 1, 4), (1, 2, 3)]}]


def solve(terms=[(43, 1, 6), (2, 1, 7)], signs=[1, -1]):
    v = sum(s * (w + Fraction(a, b)) for s, (w, a, b) in zip(signs, terms))
    v = Fraction(v)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(terms=[(43, 1, 6), (2, 1, 7)], signs=[1, -1]):
    d = 1
    while any(d % b for _, _, b in terms):
        d += 1
    p = sum(s * (w * b + a) * (d // b) for s, (w, a, b) in zip(signs, terms))
    g = max(k for k in range(1, d + 1) if p % k == 0 and d % k == 0)
    return (p // g, d // g) if d // g != 1 else p // g
