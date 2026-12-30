"""ข้อ 30 — The even places are 3 + k(k − 1).

``check`` adds the steps 2, 4, 6, …; n is the place."""
PARAMS = {'n': 30}
ANSWER = 213
VARIANTS = [{'n': 28}]


def solve(n=30):
    k = n // 2
    return 2 ** (k + 1) if n % 2 else 3 + k * (k - 1)


def check(n=30):
    row, power, x, step = [], 2, 3, 2
    while len(row) < n:
        row += [power, x]
        power, x, step = 2 * power, x + step, step + 2
    assert row[:10] == [2, 3, 4, 5, 8, 9, 16, 15, 32, 23]
    return row[n - 1]
