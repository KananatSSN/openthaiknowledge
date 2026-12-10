"""ข้อ 8 — 5/4 > 7/8 > 9/16 > 13/24 (option 2).

The answer is the option listed in the asked order. ``solve`` compares exact fractions; ``check`` sorts decimals."""

from fractions import Fraction

PARAMS = {'options': (('5/4', '9/16', '7/8', '13/24'), ('5/4', '7/8', '9/16', '13/24'), ('13/24', '9/16', '7/8', '5/4'), ('9/16', '7/8', '5/4', '13/24')), 'desc': True}
ANSWER = 2
VARIANTS = [{'desc': False}, {'options': (('5/4', '7/8', '9/16', '13/24'), ('5/4', '9/16', '7/8', '13/24'), ('13/24', '9/16', '7/8', '5/4'), ('9/16', '7/8', '5/4', '13/24'))}, {'options': (('9/16', '7/8', '5/4', '13/24'), ('13/24', '9/16', '7/8', '5/4'), ('5/4', '9/16', '7/8', '13/24'), ('5/4', '7/8', '9/16', '13/24'))}]


def solve(options=(('5/4', '9/16', '7/8', '13/24'), ('5/4', '7/8', '9/16', '13/24'), ('13/24', '9/16', '7/8', '5/4'), ('9/16', '7/8', '5/4', '13/24')), desc=True):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    def ok(seq):
        vals = [q(s) for s in seq]
        return all(vals[i] > vals[i + 1] for i in range(len(vals) - 1)) if desc else all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
    hits = [k for k, o in enumerate(options, 1) if ok(o)]
    assert len(hits) == 1
    return hits[0]


def check(options=(('5/4', '9/16', '7/8', '13/24'), ('5/4', '7/8', '9/16', '13/24'), ('13/24', '9/16', '7/8', '5/4'), ('9/16', '7/8', '5/4', '13/24')), desc=True):
    def q(s):
        tot = 0.0
        for p in str(s).split():
            a, _, b = p.partition("/")
            tot += float(a) / float(b) if b else float(a)
        return tot
    hits = []
    for k, o in enumerate(options, 1):
        vals = [q(s) for s in o]
        if vals == sorted(vals, reverse=desc) and len(set(vals)) == len(vals):
            hits.append(k)
    return hits[0] if len(hits) == 1 else None
