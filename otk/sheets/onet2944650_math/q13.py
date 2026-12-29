"""ข้อ 13 — The factors are 101 − n and 2n + 1: 81 × 41.

``check`` steps along the sequence."""
PARAMS = {'n': 20}
ANSWER = '81 × 41'
VARIANTS = [{'n': 21}]


def solve(n=20):
    return f'{101 - n} × {2 * n + 1}'


def check(n=20):
    a, b = 100, 3
    for _ in range(n - 1):
        a, b = a - 1, b + 2
    return f'{a} × {b}'
