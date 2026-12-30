"""ข้อ 25 — The splittings of 10 into three parts.

``check`` sorts all ordered splittings; n is the 10."""
PARAMS = {'n': 10}
ANSWER = 8
VARIANTS = [{'n': 12}]


def solve(n=10):
    return sum(a <= b <= n - a - b for a in range(1, n) for b in range(1, n))


def check(n=10):
    return len({tuple(sorted((a, b, n - a - b))) for a in range(1, n) for b in range(1, n - a)})

