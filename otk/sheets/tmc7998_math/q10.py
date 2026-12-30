"""ข้อ 10 — Four numbers in a row add up to 4I + 6; 2021 = 4 · 503 + 9 needs the last three moved up by one: C − I = 4.

``check`` searches the numbers near the mean; s is the 2021."""
from itertools import combinations

PARAMS = {'s': 2021}
ANSWER = 4
VARIANTS = [{'s': 2022}]


def solve(s=2021):
    return 3 if (s - 6) % 4 == 0 else 4


def check(s=2021):
    m = s // 4
    return min(c[3] - c[0] for c in combinations(range(m - 8, m + 9), 4) if sum(c) == s)

