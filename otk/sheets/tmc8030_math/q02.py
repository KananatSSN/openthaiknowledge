"""ข้อ 2 — 1/9 + 1/11 + 1/101 = (1111 + 909 + 99)/9999 = 2119/9999: a, b, c, d = 2, 1, 1, 9 and d > a > b.

``check`` finds the digits by long division; last is the 101."""
from fractions import Fraction

PARAMS = {'last': 101}
ANSWER = 'A'
VARIANTS = [{'last': 9}]


def solve(last=101):
    a, b, c, d = map(int, f'{1111 + 909 + 9999 // last:04d}')
    return ', '.join(k for k, ok in zip('ABCD', (d > a > b, c > d > a, b > c > d, a > b > c)) if ok) or 'E'


def check(last=101):
    v, digits = Fraction(1, 9) + Fraction(1, 11) + Fraction(1, last), []
    for _ in range(8):
        v *= 10
        digits.append(int(v))
        v -= int(v)
    a, b, c, d = digits[:4]
    assert digits[4:] == digits[:4]
    return ', '.join(k for k, ok in zip('ABCD', (d > a > b, c > d > a, b > c > d, a > b > c)) if ok) or 'E'
