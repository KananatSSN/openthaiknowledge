"""ข้อ 25 — the last three must be distinct with sum 15 and least sum of squares: {4, 5, 6} (77), so the first six give 285 − 77 = 208.

The answer is a₁² + … + a₆² for target t. ``check`` tries every triple."""

PARAMS = {'t': 15}
ANSWER = 208
VARIANTS = [{'t': 12}, {'t': 20}, {'t': 7}]
NOTE = 'For t ≡ 1 or 2 (mod 3) the closest distinct triples are (m − 1, m, m + 2) and (m − 1, m + 1, m + 2).'


def solve(t=15):
    m = t // 3
    trip = {0: (m - 1, m, m + 1), 1: (m - 1, m, m + 2), 2: (m - 1, m + 1, m + 2)}[t % 3]
    return 285 - sum(x * x for x in trip)


def check(t=15):
    from itertools import combinations
    best = min((sum(x * x for x in c), c) for c in combinations(range(1, 10), 3) if sum(c) == t)
    return 285 - best[0]
