"""ข้อ 4 — 56 − 32.

``check`` takes the oranges away one by one; e is the 32."""
PARAMS = {'e': 32}
ANSWER = 24
VARIANTS = [{'e': 17}]


def solve(e=32):
    return 56 - e


def check(e=32):
    left = 56
    for _ in range(e):
        left -= 1
    return left

