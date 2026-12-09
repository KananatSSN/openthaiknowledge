"""ข้อ 21 — four rolls with 4 the only mode: 4 four times (1), three times (4·5 = 20), or twice with the other two different and not 4
(6·5·4 = 120): 141/1296 = 47/432.

The answer is the probability. ``check`` lists all 1296 outcomes."""

PARAMS = {'rolls': 4, 'face': 4}
ANSWER = 47 / 432
VARIANTS = [{'rolls': 3}, {'rolls': 5}, {'face': 6}]
TOL = 1e-12


def solve(rolls=4, face=4):
    from math import comb
    from itertools import product
    total = 0
    for k in range(1, rolls + 1):
        rest = rolls - k
        # the other faces each appear fewer than k times
        ways = 0
        for counts in product(range(k), repeat=5):
            if sum(counts) == rest:
                w = comb(rolls, k)
                left = rest
                for c in counts:
                    w *= comb(left, c)
                    left -= c
                ways += w
        total += ways
    return total / 6 ** rolls


def check(rolls=4, face=4):
    from itertools import product
    hits = 0
    for t in product(range(1, 7), repeat=rolls):
        c = {f: t.count(f) for f in set(t)}
        top = max(c.values())
        if [f for f, v in c.items() if v == top] == [face]:
            hits += 1
    return hits / 6 ** rolls
