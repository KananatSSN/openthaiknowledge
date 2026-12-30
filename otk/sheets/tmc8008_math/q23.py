"""ข้อ 23 — The digits lack 3 from 99999: 5 numbers with four 9s, 20 with three and 10 with two: 20 + 60 + 20 = 100.

``check`` goes through all five-digit numbers; s is the 42."""
from itertools import product

PARAMS = {'s': 42}
ANSWER = 100
VARIANTS = [{'s': 43}]


def solve(s=42):
    return sum(v.count(0) for v in product(range(46 - s), repeat=5) if sum(v) == 45 - s)


def check(s=42):
    return sum(str(n).count('9') for n in range(10000, 100000) if sum(map(int, str(n))) == s)

