"""ข้อ 12 — a = |b| gives five pairs; a = −2b² gives (0, 0) again, (−2, 1) and (−2, −1): 7.

``check`` tests all pairs."""
PARAMS = {'n': 2, 'k': 2}
ANSWER = 7
VARIANTS = [{'n': 3}, {'k': 1, 'n': 4}]


def solve(n=2, k=2):
    return 2 * n + 1 + 2 * sum(k * b * b <= n for b in range(1, n + 1))


def check(n=2, k=2):
    A = range(-n, n + 1)
    return sum(a == abs(b) or a == -k * b * b for a in A for b in A)
