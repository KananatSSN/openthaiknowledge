"""ข้อ 19 — 2005 → 49 → 169 → 256 → 169 → …; from the third step on odd steps give 256.

``check`` runs all the steps."""
PARAMS = {'m': 2005}
ANSWER = 256
VARIANTS = [{'m': 2004}]


def solve(m=2005):
    return {1: 49, 2: 169}.get(m, 256 if m % 2 else 169)


def check(m=2005):
    n = 2005
    for _ in range(m):
        n = sum(map(int, str(n))) ** 2
    return n
