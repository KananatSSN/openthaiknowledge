"""ข้อ 16 — The fewer pieces, the longer each: b, c, a. The answer is the option number.

``check`` takes a table of 252 units; n lists the numbers of spoons, ladles and chopsticks."""
from fractions import Fraction

PARAMS = {'n': (12, 7, 9), 'o': ('acb', 'abc', 'bca', 'bac', 'cba')}
ANSWER = 3
VARIANTS = [{'n': (12, 9, 7), 'o': ('acb', 'abc', 'bca', 'bac', 'cba')}]


def solve(n=(12, 7, 9), o=('acb', 'abc', 'bca', 'bac', 'cba')):
    length = {w: Fraction(1, k) for w, k in zip('abc', n)}
    return o.index(''.join(sorted(length, key=length.get, reverse=True))) + 1


def check(n=(12, 7, 9), o=('acb', 'abc', 'bca', 'bac', 'cba')):
    table = n[0] * n[1] * n[2]
    a, b, c = (table // k for k in n)
    value = {'a': a, 'b': b, 'c': c}
    return next(k for k, w in enumerate(o, 1) if value[w[0]] > value[w[1]] > value[w[2]])

