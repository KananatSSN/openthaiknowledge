"""ข้อ 11 — 19 · 42.

``check`` tries the numbers; s is the 61."""
PARAMS = {'s': 61}
ANSWER = 798
VARIANTS = [{'s': 59}]


def solve(s=61):
    return (s - 42) * 42


def check(s=61):
    n = next(v for v in range(s) if 42 + v == s)
    return sum([42] * n)

