"""ข้อ 3 — the deposits 100, 105, 110, … form an arithmetic sequence; add 24 of them.

``check`` adds the deposits month by month."""
PARAMS = {'first': 100, 'step': 5, 'years': 2}
ANSWER = 3780
VARIANTS = [{'years': 1}, {'first': 200, 'step': 10}]


def solve(first=100, step=5, years=2):
    n = 12 * years
    return n * (2 * first + (n - 1) * step) // 2


def check(first=100, step=5, years=2):
    total, deposit = 0, first
    for _ in range(12 * years):
        total += deposit
        deposit += step
    return total
