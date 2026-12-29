"""ข้อ 32 — Two good pairs, {3, 1} and {3, 2}, among n(n − 1)/2: 4/(n(n − 1)).

``check`` lists the pairs for several n."""
from fractions import Fraction as F
from itertools import combinations

PARAMS = {'card': 3}
ANSWER = '4'
VARIANTS = [{'card': 2}]


def solve(card=3):
    return {2: '2', 3: '3', 4: '4'}[2 * (card - 1)]


def check(card=3):
    def p(n):
        c = list(combinations(range(1, n + 1), 2))
        return F(sum(max(x) == card for x in c), len(c))
    opts = (lambda n: F(2, n * n), lambda n: F(2, n * (n - 1)), lambda n: F(3, n * (n - 1)), lambda n: F(4, n * (n - 1)))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(o(n) == p(n) for n in range(3, 10)))
