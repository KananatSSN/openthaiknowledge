"""ข้อ 15 — Backwards: 480, 720, 840, 900, 930.

``check`` tries the money he had; n is the number of crossings."""
PARAMS = {'n': 5}
ANSWER = 930
VARIANTS = [{'n': 4}]


def solve(n=5):
    x = 0
    for _ in range(n):
        x = (x + 960) // 2
    return x


def check(n=5):
    for m in range(1, 961):
        x = m
        for _ in range(n):
            x = 2 * x - 960
        if x == 0:
            return m

