"""ข้อ 11 — 3·2⁴ = 48 proper colourings, less the 12 that use one colour at positions 1, 3, 5: 36.

The answer is the count for n posts, c colours and at most cap of each. ``solve`` runs a DP; ``check`` lists every colouring."""

PARAMS = {'n': 5, 'c': 3, 'cap': 2}
ANSWER = 36
VARIANTS = [{'n': 6}, {'c': 4}, {'n': 6, 'c': 3, 'cap': 3}]


def solve(n=5, c=3, cap=2):
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def go(i, last, used):
        if i == n:
            return 1
        tot = 0
        for col in range(c):
            if col != last and used[col] < cap:
                u = list(used)
                u[col] += 1
                tot += go(i + 1, col, tuple(u))
        return tot
    return go(0, -1, tuple([0] * c))


def check(n=5, c=3, cap=2):
    from itertools import product
    return sum(1 for p in product(range(c), repeat=n)
               if all(p[i] != p[i + 1] for i in range(n - 1)) and all(p.count(x) <= cap for x in range(c)))
