"""ข้อ 19 — the options are graphs. Read from the page (ticks at 1, 2, 3, 4), each shows a V-shaped curve A and a line L:
  1. A = |x − 2| − 2 (opens up, zeros 0 and 4), L = −x/2;
  2. A = |x| − 1 (opens up), L = x/3 + 1/2;
  3. A = 2 − |x − 2| (opens down, zeros 0 and 4), L = x/3 (through the origin, meeting A at x = 3);
  4. A = 2 − |x − 2|, L = (4 − x)/2 (falling, meeting A at x = 4/3 and x = 4);
  5. A = 2 − |x| (opens down, zeros ±2), L = (x + 1)/3.
Only option 3 has a choice of f and g with {f ≤ g} = [0, 3] and {g ≥ 0} = [0, 4] (f = L, g = A). Only that
option's exact shape matters; the others fail for reasons a rough reading already shows.

The answer is the option (and either assignment of f, g) giving the two solution sets, each a tuple of
closed intervals with None for ±∞. ``solve`` finds the sets exactly from the kinks and crossing points;
``check`` samples a fine grid."""

from fractions import Fraction as F

OPTIONS = {
    1: (lambda x: abs(x - 2) - 2, lambda x: -x / 2, (2,)),
    2: (lambda x: abs(x) - 1, lambda x: x / 3 + F(1, 2), (0,)),
    3: (lambda x: 2 - abs(x - 2), lambda x: x / 3, (2,)),
    4: (lambda x: 2 - abs(x - 2), lambda x: (4 - x) / 2, (2,)),
    5: (lambda x: 2 - abs(x), lambda x: (x + 1) / 3, (0,)),
}
PARAMS = {'f_le_g': ((0, 3),), 'g_ge_0': ((0, 4),)}
ANSWER = 3
VARIANTS = [{'f_le_g': ((F(4, 3), 4),)}, {'f_le_g': ((F(-5, 2), F(5, 4)),), 'g_ge_0': ((-2, 2),)},
            {'f_le_g': ((None, 0), (3, None)), 'g_ge_0': ((0, None),)}]

BIG = 1000


def _set_exact(h, kinks):
    """{x : h(x) ≤ 0} for piecewise-linear h with the given kinks, as closed intervals."""
    pts = sorted({F(-BIG), F(BIG), *map(F, kinks)})
    crit = set(pts)
    for a, b in zip(pts, pts[1:]):
        ha, hb = h(a), h(b)
        if ha != hb and ha * hb <= 0:
            crit.add(a + (b - a) * ha / (ha - hb))
    crit = sorted(crit)
    probe = sorted(set(crit) | {(a + b) / 2 for a, b in zip(crit, crit[1:])})
    out, start, prev = [], None, None
    for x in probe:
        if h(x) <= 0 and start is None:
            start = x
        if h(x) > 0 and start is not None:
            out.append((start, prev))
            start = None
        prev = x
    if start is not None:
        out.append((start, prev))
    return tuple((None if a == -BIG else a, None if b == BIG else b) for a, b in out)


def _norm(spec):
    return tuple((None if a is None else F(a), None if b is None else F(b)) for a, b in spec)


def solve(f_le_g=((0, 3),), g_ge_0=((0, 4),)):
    hits = set()
    for o, (A, L, kinks) in OPTIONS.items():
        for f, g in ((L, A), (A, L)):
            if (_set_exact(lambda x: f(x) - g(x), kinks) == _norm(f_le_g)
                    and _set_exact(lambda x: -g(x), kinks) == _norm(g_ge_0)):
                hits.add(o)
    return hits.pop() if len(hits) == 1 else None


def _set_grid(h):
    step = F(1, 240)
    xs = [F(-60) + i * step for i in range(int(120 / step) + 1)]
    out, start, prev = [], None, None
    for x in xs:
        ok = h(x) <= 0
        if ok and start is None:
            start = x
        if not ok and start is not None:
            out.append((start, prev))
            start = None
        prev = x
    if start is not None:
        out.append((start, prev))
    fix = lambda v, edge: None if v == edge else v.limit_denominator(12)
    return tuple((fix(a, xs[0]), fix(b, xs[-1])) for a, b in out)


def check(f_le_g=((0, 3),), g_ge_0=((0, 4),)):
    hits = set()
    for o, (A, L, _) in OPTIONS.items():
        for f, g in ((L, A), (A, L)):
            if (_set_grid(lambda x: f(x) - g(x)) == _norm(f_le_g)
                    and _set_grid(lambda x: -g(x)) == _norm(g_ge_0)):
                hits.add(o)
    return hits.pop() if len(hits) == 1 else None
