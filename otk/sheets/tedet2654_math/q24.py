"""ข้อ 24 — 6 + 24 + 24 + 12 ways of writing a fraction.

``check`` writes all of them; d lists the digits."""
from itertools import permutations

PARAMS = {'d': (1, 3, 5, 7)}
ANSWER = 66
VARIANTS = [{'d': (1, 3, 5)}]


def solve(d=(1, 3, 5, 7)):
    def ways(k):
        out = 1
        for v in range(k):
            out *= len(d) - v
        return out
    n = len(d)
    return sum(ways(i + j) // (2 if i == j else 1) for i in range(1, n) for j in range(i, n) if i + j <= n)


def check(d=(1, 3, 5, 7)):
    written = set()
    for k in range(2, len(d) + 1):
        for p in permutations(map(str, d), k):
            for i in range(1, k):
                top, low = int(''.join(p[:i])), int(''.join(p[i:]))
                if top < low:
                    written.add((top, low))
    return len(written)

