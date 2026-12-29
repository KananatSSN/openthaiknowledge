"""ข้อ 9 — n is a multiple of lcm(45, 75) = 225 between 100 and 1000; only 675 leaves 3 on division by 7.

``check`` tests every number of the range."""
from math import lcm

PARAMS = {'a': 45, 'b': 75, 'm': 7, 'r': 3}
ANSWER = 675
VARIANTS = [{'r': 1}, {'a': 40, 'b': 60, 'm': 11, 'r': 9}]


def solve(a=45, b=75, m=7, r=3):
    k = lcm(a, b)
    return sum(n for n in range(k, 1001, k) if n >= 100 and n % m == r)


def check(a=45, b=75, m=7, r=3):
    return sum(n for n in range(100, 1001) if n % a == 0 == n % b and (n - r) % m == 0)
