"""ข้อ 15 — a = 112, and the sum 954 gives the mean 106.

``check`` tries a; r is the 14."""
from statistics import mean

PARAMS = {'r': 14}
ANSWER = 106
VARIANTS = [{'r': 23}]


def solve(r=14):
    return (842 + 98 + r) / 9


def check(r=14):
    v = [98, 100, 101, 104, 109, 109, 110, 111]
    a = next(k for k in range(111, 300) if k - min(v) == r)
    return mean([*v, a])

