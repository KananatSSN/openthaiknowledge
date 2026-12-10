"""ข้อ 2 — 351/117 = 3 = 51/17 (option 3); the other pairs differ.

Each option is (left, right). The answer is the equal pair. ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'options': (('69/23', '1/3'), ('130/245', '26/48'), ('351/117', '51/17'), ('192/72', '8/2'))}
ANSWER = 3
VARIANTS = [{'options': (('351/117', '51/17'), ('69/23', '1/3'), ('130/245', '26/48'), ('192/72', '8/2'))}, {'options': (('69/23', '3/1'), ('130/245', '26/48'), ('351/117', '50/17'), ('192/72', '8/2'))}, {'options': (('69/23', '1/3'), ('130/245', '26/48'), ('351/117', '50/17'), ('192/72', '8/3'))}]


def solve(options=(('69/23', '1/3'), ('130/245', '26/48'), ('351/117', '51/17'), ('192/72', '8/2'))):
    def q(s):
        parts = str(s).split()
        return sum((Fraction(p) for p in parts), Fraction(0))
    hits = [k for k, (a, b) in enumerate(options, 1) if q(a) == q(b)]
    assert len(hits) == 1
    return hits[0]


def check(options=(('69/23', '1/3'), ('130/245', '26/48'), ('351/117', '51/17'), ('192/72', '8/2'))):
    hits = []
    for k, (a, b) in enumerate(options, 1):
        (p, r), (s, t) = (tuple(map(int, x.split("/"))) for x in (a, b))
        if p * t == s * r:
            hits.append(k)
    return hits[0] if len(hits) == 1 else None
