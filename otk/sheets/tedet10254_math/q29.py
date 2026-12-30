"""ข้อ 29 — 7 years and 41 days. The answer is the option number.

``check`` walks through the months."""
PARAMS = {'o': [2594, 2595, 2596, 2597, 2598]}
ANSWER = 3
VARIANTS = [{'o': [2595, 2596, 2597, 2598, 2594]}]


def solve(o=[2594, 2595, 2596, 2597, 2598]):
    return o.index(7 * 365 + (31 - 28) + 31 + 7) + 1


def check(o=[2594, 2595, 2596, 2597, 2598]):
    size = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    d, m, y, count = 28, 7, 2561, 0
    while (d, m, y) != (7, 9, 2568):
        d += 1
        if d > size[m - 1]:
            d, m = 1, m + 1
        if m > 12:
            m, y = 1, y + 1
        count += 1
    return next(k for k, x in enumerate(o, 1) if x == count)

