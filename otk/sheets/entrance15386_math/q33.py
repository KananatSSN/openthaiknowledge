"""ข้อ 33 — the denial keeps the premise and denies y = 0.

``check`` works the four statements out for every rule on a universe of two, writing P, Q and R for the three parts."""
from itertools import product

PARAMS = {'deny': True}
ANSWER = '3'
VARIANTS = [{'deny': False}]


def solve(deny=True):
    return '3' if deny else 'ไม่มี'


def check(deny=True):
    # P(x, y): xy = 0, Q(x): x = 0, R(y): y = 0, as free truth values
    left = {1, 2, 3, 4}
    U = (0, 1)
    for p in product((True, False), repeat=4):
        for q in product((True, False), repeat=2):
            for r in product((True, False), repeat=2):
                def P(x, y, p=p):
                    return p[2 * x + y]
                goal = all(any(not (P(x, y) and not q[x]) or r[y] for y in U) for x in U) != deny
                said = (any(all((P(x, y) or q[x]) and not r[y] for y in U) for x in U),
                        any(all((not P(x, y) and q[x]) or r[y] for y in U) for x in U),
                        any(all((P(x, y) and not q[x]) and not r[y] for y in U) for x in U),
                        any(all((P(x, y) or not q[x]) and not r[y] for y in U) for x in U))
                left &= {i for i, s in enumerate(said, 1) if s == goal}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
