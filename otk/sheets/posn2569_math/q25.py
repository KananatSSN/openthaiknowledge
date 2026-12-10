"""ข้อ 25 — the three distinct labels with sum 15 and least square sum are 4, 5, 6 (77), leaving 285 − 77 = 208.

The answer is the first-six square sum for labels 1..n and last-three sum T. ``solve`` enumerates 3-sets; ``check`` enumerates
ordered triples."""

PARAMS = {'n': 9, 'T': 15}
ANSWER = 208
VARIANTS = [{'T': 12}, {'T': 20}, {'n': 10, 'T': 18}]


def solve(n=9, T=15):
    from itertools import combinations
    best = min(sum(x * x for x in c) for c in combinations(range(1, n + 1), 3) if sum(c) == T)
    return n * (n + 1) * (2 * n + 1) // 6 - best


def check(n=9, T=15):
    from itertools import permutations
    labels = range(1, n + 1)
    best = min((x * x + y * y + z * z, (x, y, z)) for x, y, z in permutations(labels, 3) if x + y + z == T)
    rest = [k for k in labels if k not in best[1]]
    return sum(k * k for k in rest)
