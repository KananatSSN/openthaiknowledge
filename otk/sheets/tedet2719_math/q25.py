"""ข้อ 25 — Step n has (n − 1)² white and 4n black tiles; n = 10.

``check`` colours the squares; d is the difference."""
PARAMS = {'d': 41}
ANSWER = 81
VARIANTS = [{'d': 56}]


def solve(d=41):
    n = next(n for n in range(1, 200) if abs((n - 1) ** 2 - 4 * n) == d)
    return (n - 1) ** 2


def check(d=41):
    for side in range(2, 60):
        white = sum(0 < r < side - 1 and 0 < c < side - 1 for r in range(side) for c in range(side))
        if abs(side * side - 2 * white) == d:
            return white

