"""ข้อ 9 — 41 is prime, so one factor is 1 = 0² + 1² and the gcd is 1.

``check`` tries all numbers; n is the 41."""
from math import gcd, isqrt

PARAMS = {'n': 41}
ANSWER = 1
VARIANTS = [{'n': 64}]


def solve(n=41):
    # a common divisor g would give g⁴ | n; with (1, 0) or a coprime pair in one factor the gcd is 1
    if all(n % g ** 4 for g in range(2, isqrt(n) + 1)):
        return 1
    return 'หลายค่า'


def check(n=41):
    r = range(isqrt(n) + 1)
    found = {gcd(a, b, c, d) for a in r for b in r for c in r for d in r if (a * a + b * b) * (c * c + d * d) == n}
    return found.pop() if len(found) == 1 else 'หลายค่า'

