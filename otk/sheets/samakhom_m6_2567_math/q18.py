"""ข้อ 18 — x − y must be above 1 and at least 4: none for 3, y ≤ 4 for 8 and y ≤ 5 for 9: 9 pairs.

ℕ is taken as the positive whole numbers. ``low`` = 1 is its least member and ``A`` the set of x. ``check`` tests each pair."""
PARAMS = {'A': (3, 8, 9), 'low': 1}
ANSWER = 9
VARIANTS = [{'low': 0}, {'A': (5, 6, 20)}, {'A': (1, 4, 12)}]


def solve(A, low):
    return sum(max(0, x - 4 - low + 1) for x in A)


def check(A, low):
    return sum(all(x - y > w and x - y >= z for w in (0, 1) for z in (2, 4)) for x in A for y in range(low, 100))
