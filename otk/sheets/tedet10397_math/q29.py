"""ข้อ 29 — 6 and 1.

``check`` swaps the digits; d is the difference."""
PARAMS = {'d': 450000000}
ANSWER = 7
VARIANTS = [{'d': 270000000}]


def solve(d=450000000):
    return 1 + 1 + d // 90000000


def check(d=450000000):
    sums = []
    for a in range(1, 10):
        for b in range(1, 10):
            x, y = int(f'{a}{b}6932075'), int(f'{b}{a}6932075')
            if max(x, y) - min(x, y) == d:
                sums.append(a + b)
    return min(sums)

