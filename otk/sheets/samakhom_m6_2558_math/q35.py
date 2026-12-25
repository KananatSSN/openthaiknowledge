"""ข้อ 35 — sin² = (1 − cos)/2; A has 2·6·10·12 = 1440 members, and the cosines add to 1 (four primes): 1439/2 = 719.5.

``n`` is the 3003, a product of different primes. ``check`` adds the squares."""
import math
from fractions import Fraction

PARAMS = {'n': 3003}
ANSWER = Fraction(1439, 2)
VARIANTS = [{'n': 30}, {'n': 35}, {'n': 7}]


def solve(n):
    count, sign, p = 1, 1, 2
    while n > 1:
        if n % p == 0:
            n //= p
            count, sign = count * (p - 1), -sign
        p += 1
    return Fraction(count - sign, 2)


def check(n):
    return sum(math.sin(k * math.pi / n) ** 2 for k in range(1, n) if math.gcd(k, n) == 1)
