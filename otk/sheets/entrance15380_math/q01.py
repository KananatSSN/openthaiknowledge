"""ข้อ 1 — 170 = 80 + 92 + 115 − 52 − 57 − 43 + t.

``check`` fills the regions for each t."""
PARAMS = {'n': 170, 'ones': (80, 92, 115), 'twos': (52, 57, 43)}
ANSWER = 35
VARIANTS = [{'n': 165}, {'ones': (85, 92, 115)}]


def solve(n=170, ones=(80, 92, 115), twos=(52, 57, 43)):
    return n - sum(ones) + sum(twos)


def check(n=170, ones=(80, 92, 115), twos=(52, 57, 43)):
    m, c, p = ones
    mc, cp, mp = twos
    for t in range(min(twos) + 1):
        regions = (t, mc - t, cp - t, mp - t, m - mc - mp + t, c - mc - cp + t, p - cp - mp + t)
        if min(regions) >= 0 and sum(regions) == n:
            return t
