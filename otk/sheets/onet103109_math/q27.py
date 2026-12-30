"""ข้อ 27 — At least one horse: 26 legs are left, 13 geese.

``check`` tries all numbers of horses; n is the 30."""
PARAMS = {'n': 30}
ANSWER = 13
VARIANTS = [{'n': 40}]


def solve(n=30):
    return (n - 4) // 2


def check(n=30):
    return max(g for g in range(1, n) for h in range(1, n) if 2 * g + 4 * h == n)

