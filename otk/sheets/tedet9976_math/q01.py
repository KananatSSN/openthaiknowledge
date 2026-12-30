"""ข้อ 1 — 49.909 is less than 49.910. The answer is the option number.

``check`` compares the greatest and the least values; o lists the orders."""
from itertools import product

PARAMS = {'o': ['abc', 'acb', 'bac', 'bca', 'cab']}
ANSWER = 5
VARIANTS = [{'o': ['acb', 'bac', 'bca', 'cab', 'abc']}]


def solve(o=['abc', 'acb', 'bac', 'bca', 'cab']):
    value = {'a': [49009 + 100 * d for d in range(10)], 'b': [48902 + 10 * d for d in range(10)], 'c': [49910 + d for d in range(10)]}
    right = [k for k, w in enumerate(o, 1) if all(x > y > z for x, y, z in product(*(value[t] for t in w)))]
    assert len(right) == 1
    return right[0]


def check(o=['abc', 'acb', 'bac', 'bca', 'cab']):
    low, high = {'a': 49009, 'b': 48902, 'c': 49910}, {'a': 49909, 'b': 48992, 'c': 49919}
    return next(k for k, w in enumerate(o, 1) if low[w[0]] > high[w[1]] and low[w[1]] > high[w[2]])

