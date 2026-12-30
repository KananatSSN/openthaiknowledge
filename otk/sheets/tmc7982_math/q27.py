"""ข้อ 27 — The last 85 terms are all 44, and 44j is first a square for j = 11: k = 2009.

``check`` adds from the end; last is the index 2020."""
from math import isqrt

PARAMS = {'last': 2020}
ANSWER = 2009
VARIANTS = [{'last': 1000}]


def solve(last=2020):
    r = isqrt(last)
    j = next(j for j in range(1, last) if isqrt(r * j) ** 2 == r * j)
    assert last - j + 1 >= r * r
    return last - j


def check(last=2020):
    S = [0]
    for n in range(1, last + 1):
        S.append(S[-1] + int(n ** 0.5 + 1e-9))
    return max(k for k in range(1, last) if isqrt(S[last] - S[k]) ** 2 == S[last] - S[k])
