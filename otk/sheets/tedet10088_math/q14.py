"""ข้อ 14 — a² = b happens for 1, 2, 3, 4 and 5.

``check`` computes all the discriminants; n is the largest number in bag A."""
PARAMS = {'n': 5}
ANSWER = 5
VARIANTS = [{'n': 4}]


def solve(n=5):
    return min(n, 6)


def check(n=5):
    return sum(4 * a * a - 4 * b == 0 for a in range(1, n + 1) for b in (1, 4, 9, 16, 25, 36))

