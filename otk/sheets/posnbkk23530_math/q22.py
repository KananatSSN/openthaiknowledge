"""ข้อ 22 — k/(13 + k) = 1/a means k(a − 1) = 13, so k = 1 (a = 14) or k = 13 (a = 2): the sum is 16.

The answer is the sum of a for m other marbles. ``check`` tries orange counts."""

PARAMS = {'m': 13}
ANSWER = 16
VARIANTS = [{'m': 12}, {'m': 6}, {'m': 30}]


def solve(m=13):
    return sum(m // k + 1 for k in range(1, m + 1) if m % k == 0)


def check(m=13):
    tot = 0
    for k in range(1, 10 * m + 1):
        if (m + k) % k == 0:
            tot += (m + k) // k
    return tot
