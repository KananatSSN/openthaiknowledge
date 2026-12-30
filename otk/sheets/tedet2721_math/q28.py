"""ข้อ 28 — The middle number is 3, 9, …, 45.

``check`` writes the list; m is the bound."""
PARAMS = {'m': 50}
ANSWER = 8
VARIANTS = [{'m': 52}]


def solve(m=50):
    return sum(k + 1 <= m for k in range(3, m + 1, 6))


def check(m=50):
    a = [k for k in range(1, m + 1) if k % 2 == 0 or k % 3 == 0]
    return sum(z - x == 2 for x, z in zip(a, a[2:]))

