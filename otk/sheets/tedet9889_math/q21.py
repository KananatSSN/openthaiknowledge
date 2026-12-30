"""ข้อ 21 — A wins in 4 of 8 cases, B and C in 2 each. The answer is the option number.

``check`` adds the chances of the numbers; a is the 8 of A."""
from fractions import Fraction
from itertools import product
from math import prod

PARAMS = {'a': 8}
ANSWER = 1
VARIANTS = [{'a': 2}]


def solve(a=8):
    wins = {'A': 0, 'B': 0, 'C': 0}
    for x, y, z in product((3, a), (7, 4), (6, 5)):
        wins['A' if x > max(y, z) else 'B' if y > z else 'C'] += 1
    fair = len(set(wins.values())) == 1
    best = [p for p in 'ABC' if wins[p] == max(wins.values())]
    ok = [best == ['A'], best == ['B'], best == ['C'], wins['B'] > wins['C'], fair]
    return ok.index(True) + 1 if ok.count(True) == 1 else tuple(k for k, w in enumerate(ok, 1) if w)


def check(a=8):
    disc = {'A': (3, a), 'B': (7, 4), 'C': (6, 5)}
    win = {p: sum(Fraction(1, 2) * prod(Fraction(sum(m < v for m in disc[r]), 2) for r in disc if r != p) for v in disc[p]) for p in disc}
    out = tuple(k for k, p in enumerate('ABC', 1) if all(win[p] > win[r] for r in win if r != p))
    out += (4,) * (win['B'] > win['C']) + (5,) * (len(set(win.values())) == 1)
    return out[0] if len(out) == 1 else out

