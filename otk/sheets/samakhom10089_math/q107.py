"""ข้อ 107 — n!/(m₁! m₂! m₃!) of the 3ⁿ numbers have these digit counts.

``check`` lists the numbers and tests the four options; the answer is the option, form = 'count' asks for the number of ways instead."""
from itertools import product
from math import factorial

PARAMS = {'form': 'probability'}
ANSWER = 'n!/(m₁! m₂! m₃! 3ⁿ)'
VARIANTS = [{'form': 'count'}]


def solve(form='probability'):
    return 'n!/(m₁! m₂! m₃! 3ⁿ)' if form == 'probability' else 'n!/(m₁! m₂! m₃!)'


def check(form='probability'):
    options = {'n!/(m₁! m₂! m₃! 3ⁿ)': lambda n: 3 ** n, 'n!/(m₁! m₂! m₃! 3!)': lambda n: 6,
               'n!/(m₁! m₂! m₃! 3! 3ⁿ)': lambda n: 6 * 3 ** n, 'n!/(m₁! m₂! m₃!)': lambda n: 1}
    left = set(options)
    for m in ((1, 1, 2), (2, 1, 2), (3, 2, 1), (4, 1, 2)):
        n = sum(m)
        rows = list(product((1, 2, 3), repeat=n))
        value = sum(tuple(r.count(d) for d in (1, 2, 3)) == m for r in rows) / (len(rows) if form == 'probability' else 1)
        base = factorial(n) / factorial(m[0]) / factorial(m[1]) / factorial(m[2])
        left = {k for k in left if abs(base / options[k](n) - value) < 1e-9}
    assert len(left) == 1
    return left.pop()
