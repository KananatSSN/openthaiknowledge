"""ข้อ 14 — 12 + 30.

``check`` finds both numbers by division; x and y are the last quotients."""
PARAMS = {'x': 2, 'y': 5}
ANSWER = 42
VARIANTS = [{'y': 7}]


def solve(x=2, y=5):
    return 2 * 3 * (x + y)


def check(x=2, y=5):
    find = lambda v: next(n for n in range(1, 999) if n % 2 == 0 and n // 2 % 3 == 0 and n // 2 // 3 == v)
    return find(x) + find(y)

