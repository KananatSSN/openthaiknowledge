"""ข้อ 2 — n divides 84 and 147, so n = 21, and 41 = 21 + 20.

``check`` tries every divisor."""
from math import gcd

PARAMS = {'a': (90, 6), 'b': (150, 3)}
ANSWER = 20
VARIANTS = [{'a': (76, 6)}, {'b': (108, 3)}]


def solve(a=(90, 6), b=(150, 3)):
    return 41 % gcd(a[0] - a[1], b[0] - b[1])


def check(a=(90, 6), b=(150, 3)):
    n = max(n for n in range(1, 200) if a[0] % n == a[1] and b[0] % n == b[1])
    return 41 % n
