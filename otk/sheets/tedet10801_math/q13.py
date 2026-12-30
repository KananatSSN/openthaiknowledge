"""ข้อ 13 — 77 and 14.

``check`` tries the hidden number; n is the number for nitrous oxide."""
PARAMS = {'n': 8}
ANSWER = 63
VARIANTS = [{'n': 9}]


def solve(n=8):
    return 77 - max(100 - 77 - n - 1, n)


def check(n=8):
    hidden = next(x for x in range(100) if 77 + x + n + 1 == 100)
    first, second, *_ = sorted((77, hidden, n), reverse=True)
    return first - second

