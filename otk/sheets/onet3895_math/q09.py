"""ข้อ 9 — The triangle AGF has 23 · 14/2 = 161, the triangle DGH 14 · 7/2 = 49: 112.

``check`` uses coordinates; a is the 9."""
PARAMS = {'a': 9}
ANSWER = 112
VARIANTS = [{'a': 10}]


def solve(a=9):
    return (a + 14) * 7 - 49


def check(a=9):
    p = [(0, 14 + a), (0, 14), (7, 0), (14, 0)]
    return abs(sum(s[0] * t[1] - t[0] * s[1] for s, t in zip(p, p[1:] + p[:1]))) / 2

