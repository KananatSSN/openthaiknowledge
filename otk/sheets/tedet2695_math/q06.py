"""ข้อ 6 — 135 ÷ 15.

``check`` draws space after space; m is the time in minutes."""
PARAMS = {'m': 135}
ANSWER = 9
VARIANTS = [{'m': 150}]


def solve(m=135):
    return m // 15


def check(m=135):
    return len(range(0, m, 15))

