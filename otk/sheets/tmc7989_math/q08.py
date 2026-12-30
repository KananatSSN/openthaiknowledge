"""ข้อ 8 — 99999 = 49 · 2022 + 921, so N = 99078 and the hundreds digit is 0.

``check`` counts down; m is the 2022."""
PARAMS = {'m': 2022}
ANSWER = 0
VARIANTS = [{'m': 2565}]


def solve(m=2022):
    return (99999 - 99999 % m) // 100 % 10


def check(m=2022):
    n = 99999
    while n % m:
        n -= 1
    return int(str(n)[2])

