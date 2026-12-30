"""ข้อ 23 — 13 + s is a multiple of 4 with 18 ≤ s ≤ 21: s = 19 and 8 games.

``check`` tries the three numbers; a and b are the 8 and the 5."""
from itertools import product

PARAMS = {'a': 8, 'b': 5}
ANSWER = 19
VARIANTS = [{'a': 7, 'b': 4}]


def solve(a=8, b=5):
    out = [s for s in range(3 * (b + 1), 3 * (a - 1) + 1) if (a + b + s) % 4 == 0 and a + b + s >= 4 * a]
    return out[0] if len(out) == 1 else None


def check(a=8, b=5):
    out = set()
    for games in range(a, 3 * a):
        miss = [games - a, games - b]                      # one boy misses each game
        for t in product(range(b + 1, a), repeat=3):
            if sum(miss) + sum(games - k for k in t) == games:
                out.add(sum(t))
    return out.pop() if len(out) == 1 else None

