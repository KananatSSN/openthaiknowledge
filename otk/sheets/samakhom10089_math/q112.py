"""ข้อ 112 — x = 1 makes p ∨ r and ~q true, so option 3 holds; x = 1 breaks option 1, x = 5 breaks option 2, and q, r never agree.

``check`` evaluates all four; u is the last member of U."""
from math import sin

PARAMS = {'u': 5}
ANSWER = '3'
VARIANTS = [{'u': 6}]


def solve(u=5):
    # u = 6: p true, q and r false, so option 2 holds and q ↔ r is true at 6
    return '3' if u == 5 else '2, 3, 4'


def check(u=5):
    U = (0, 1, 4, u)

    def p(x):
        return sin(x) < 0

    def q(x):
        return x % 5 == 0

    def r(x):
        return (x * x - 5 * x + 4) * (x * x + 1) == 0
    good = (all(not r(x) or (p(x) and q(x)) for x in U), all(not (p(x) and q(x)) or r(x) for x in U),
            any(not (p(x) or r(x)) or not q(x) for x in U), any(q(x) == r(x) for x in U))
    return ', '.join(k for k, ok in zip('1234', good) if ok)
