"""ข้อ 29 — f(x) = x + 1 on [−5, 5] and g(x) = 3x + 7 on [−3, 6]. D_fg = [−3, 5]; g − f = 2x + 6 vanishes at −3, so D_(f/(g−f)) =
(−3, 5] (true); D_(g/f) leaves out −1; D_(f/g) leaves out −7/3, not −1. Option 2.

The answer is the true option (a tuple if several). ``solve`` builds each domain as exact intervals and compares; ``check`` tests
membership on a grid.
"""

from fractions import Fraction

PARAMS = {"f": (1, 1, -5, 5), "g": (3, 7, -3, 6)}
ANSWER = 2
VARIANTS = [{"f": (1, 1, -4, 5)}, {"g": (3, 7, -3, 7)}, {"f": (1, 1, -5, 6), "g": (3, 7, -3, 5)}]
# options: (kind, intervals as (lo, hi, lo closed, hi closed))
_OPT = {1: ("fg", ((-5, 6, True, True),)), 2: ("f/(g-f)", ((-3, 5, False, True),)), 3: ("g/f", ((-3, 5, True, True),)),
        4: ("f/g", ((-3, -1, False, False), (-1, 5, False, True)))}


def _den(kind, f, g):
    return {"fg": None, "f/(g-f)": (g[0] - f[0], g[1] - f[1]), "g/f": (f[0], f[1]), "f/g": (g[0], g[1])}[kind]


def _pick(hits):
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(f=(1, 1, -5, 5), g=(3, 7, -3, 6)):
    lo, hi = max(f[2], g[2]), min(f[3], g[3])
    hits = []
    for o, (kind, want) in _OPT.items():
        pieces = [(Fraction(lo), Fraction(hi), True, True)]
        d = _den(kind, f, g)
        if d and d[0] != 0:
            z = Fraction(-d[1], d[0])
            new = []
            for a, b, ac, bc in pieces:
                if a < z < b:
                    new += [(a, z, ac, False), (z, b, False, bc)]
                elif z == a:
                    new.append((a, b, False, bc))
                elif z == b:
                    new.append((a, b, ac, False))
                else:
                    new.append((a, b, ac, bc))
            pieces = new
        if tuple(pieces) == tuple((Fraction(a), Fraction(b), c1, c2) for a, b, c1, c2 in want):
            hits.append(o)
    return _pick(hits)


def check(f=(1, 1, -5, 5), g=(3, 7, -3, 6)):
    xs = [Fraction(k, 6) for k in range(-60, 61)]
    hits = []
    for o, (kind, want) in _OPT.items():
        d = _den(kind, f, g)

        def dom(x):
            return f[2] <= x <= f[3] and g[2] <= x <= g[3] and (d is None or d[0] * x + d[1] != 0)

        def opt(x):
            return any((a < x or (c1 and a == x)) and (x < b or (c2 and x == b)) for a, b, c1, c2 in want)

        if all(dom(x) == opt(x) for x in xs):
            hits.append(o)
    return _pick(hits)
