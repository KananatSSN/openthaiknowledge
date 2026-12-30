"""ข้อ 15 — n!/(n₁! … n₆!) of the 6ⁿ throws have these counts.

``check`` tests the options on small throws; form = 'count' asks for the number of ways."""
from itertools import product
from math import factorial, prod

PARAMS = {'form': 'probability'}
ANSWER = 'n!/(6ⁿ n₁!…n₆!)'
VARIANTS = [{'form': 'count'}]


def solve(form='probability'):
    return 'n!/(6ⁿ n₁!…n₆!)' if form == 'probability' else 'n!/(n₁!…n₆!)'


def check(form='probability'):
    options = {'n₁!…n₆!/(6ⁿ 6! n!)': lambda n, p: p / (6 ** n * 720 * factorial(n)),
               'n₁!…n₆!/(6ⁿ n!)': lambda n, p: p / (6 ** n * factorial(n)),
               'n!/(6ⁿ 6! n₁!…n₆!)': lambda n, p: factorial(n) / (6 ** n * 720 * p),
               'n!/(6ⁿ n₁!…n₆!)': lambda n, p: factorial(n) / (6 ** n * p), 'n!/(n₁!…n₆!)': lambda n, p: factorial(n) / p}
    left = set(options)
    for m in ((2, 1, 0, 0, 1, 0), (0, 3, 0, 1, 0, 0), (1, 1, 1, 1, 1, 0)):
        n = sum(m)
        count = sum(tuple(t.count(j) for j in range(6)) == m for t in product(range(6), repeat=n))
        value = count / 6 ** n if form == 'probability' else count
        left = {k for k in left if abs(options[k](n, prod(map(factorial, m))) - value) < 1e-12}
    assert len(left) == 1
    return left.pop()
