"""ข้อ 12 — The digits are 6; 1, 6; 2, 3; or 1, 2, 3: 1 + 2 + 2 + 6 = 11 numbers.

``check`` tests the numbers with up to five digits; p is the 6."""
from itertools import combinations
from math import factorial, prod

PARAMS = {'p': 6}
ANSWER = 11
VARIANTS = [{'p': 12}]


def solve(p=6):
    return sum(factorial(k) for k in range(1, 6) for c in combinations(range(1, 10), k) if prod(c) == p)


def check(p=6):
    count = 0
    for n in range(1, 100000):
        s = str(n)
        if len(set(s)) == len(s) and prod(map(int, s)) == p:
            count += 1
    return count

