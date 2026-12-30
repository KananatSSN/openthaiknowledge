"""ข้อ 15 — a₂₀₀ = 1 + (0 + 1 + … + 199) = 19901.

``check`` runs the recurrence; n is the index."""
PARAMS = {'n': 200}
ANSWER = 19901
VARIANTS = [{'n': 100}]


def solve(n=200):
    return 1 + n * (n - 1) // 2


def check(n=200):
    a = 1
    for k in range(n):
        a += k
    return a
