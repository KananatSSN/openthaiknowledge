"""ข้อ 17 — The digits are 0, 1, 3, 5 or 0, 2, 3, 4.

``check`` goes through all even four-digit numbers; m is the 9."""
from itertools import combinations

PARAMS = {'m': 9}
ANSWER = 20
VARIANTS = [{'m': 3}]


def solve(m=9):
    n = 0
    for s in combinations(range(6), 4):
        if sum(s) % m == 0:
            for last in s:
                if last % 2 == 0:
                    n += 6 if last == 0 or 0 not in s else 4
    return n


def check(m=9):
    return sum(1 for n in range(1000, 5433, 2) if n % m == 0 and len(set(str(n))) == 4 and max(str(n)) <= '5')

