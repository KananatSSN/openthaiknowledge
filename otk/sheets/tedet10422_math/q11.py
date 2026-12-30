"""ข้อ 11 — 23 · 28 = 644.

``check`` counts down; n is the bound of the second sentence."""
PARAMS = {'n': 659}
ANSWER = 28
VARIANTS = [{'n': 599}]


def solve(n=659):
    x = (n - 1) // 23
    assert 34 * x > 778
    return x


def check(n=659):
    x = 999
    while not (34 * x > 778 and x * 23 < n):
        x -= 1
    return x

