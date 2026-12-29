"""ข้อ 36 — y ≥ 5 needs x ≥ 11, and x must be odd: (11, 5) and (13, 6), 2 pairs.

``check`` goes through A × A."""

PARAMS = {'low': 5, 'high': 14}
ANSWER = 2
VARIANTS = [{'low': 3}, {'high': 21}, {'low': 1, 'high': 30}]


def solve(low=5, high=14):
    # x = 2y + 1 with y from low to (high − 1)/2
    return max(0, (high - 1) // 2 - low + 1)


def check(low=5, high=14):
    A = range(low, high + 1)
    return sum(2 * y == x - 1 for x in A for y in A)
