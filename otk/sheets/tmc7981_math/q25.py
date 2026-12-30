"""ข้อ 25 — a₁ to a₉₉ run through the blocks 1, …, 9; block k has one more odd index for odd k and one more even index for even k:
1·3·5·7·9/(2·4·6·8·10) = 63/256 and the sum is 319.

``check`` multiplies the fractions; last is the last even index."""
from fractions import Fraction
from math import isqrt

PARAMS = {'last': 102}
ANSWER = 319
VARIANTS = [{'last': 80}]


def solve(last=102):
    value = Fraction(1)
    k = 1
    while k * k <= last:
        size = min(last, k * k + 2 * k) - k * k + 1
        if size % 2:
            value = value * k if k % 2 else value / k
        k += 1
    return value.numerator + value.denominator


def check(last=102):
    value = Fraction(1)
    for n in range(1, last + 1, 2):
        value *= Fraction(isqrt(n), isqrt(n + 1))
    return value.numerator + value.denominator
