"""ข้อ 22 — 1 − 2 + 3 − 4 + … − 2556 = −1278.

``check`` moves the point step by step; n is the 2556."""
PARAMS = {'n': 2556}
ANSWER = -1278
VARIANTS = [{'n': 2555}]


def solve(n=2556):
    return -n // 2 if n % 2 == 0 else (n + 1) // 2


def check(n=2556):
    x = 0
    for k in range(1, n + 1):
        x += k if k % 2 else -k
    return x
