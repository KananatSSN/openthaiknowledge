"""ข้อ 10 — 10 + 15 − 22.

``check`` places the points on a scale; d is the length AD."""
PARAMS = {'d': 22}
ANSWER = 3
VARIANTS = [{'d': 20}]


def solve(d=22):
    return 10 + 15 - d


def check(d=22):
    a, c = 0, 10
    b = a + d - 15
    assert a < b < c < d
    return c - b

