"""ข้อ 9 — 650 + 340 = 990.

``check`` fills the train with each pair; s is the 1,000 seats."""
from itertools import combinations

PARAMS = {'s': 1000}
ANSWER = 990
VARIANTS = [{'s': 985}]


def solve(s=1000):
    return max(a + b for a, b in combinations((560, 650, 420, 340), 2) if a + b <= s)


def check(s=1000):
    n = (560, 650, 420, 340)
    for total in range(s, 0, -1):
        if any(total - v in n and total - v != v for v in n):
            return total
    return None

