"""ข้อ 2 — r1: x = |y| − 1 pairs x = 0 with y = ±1, so it is not a function; r2: y = x² − 2x is a function but not one-to-one (x = 0 and
x = 2 both give 0): option 2.

The answer is the option. ``solve`` reads the forms (x = |y| + c is never a function; a quadratic is a function, one-to-one only when it is
linear); ``check`` samples points of each relation.
"""

from fractions import Fraction

PARAMS = {"r2": (1, -2, 0)}
ANSWER = 2
VARIANTS = [{"r2": (0, 3, 1)}, {"r2": (2, 5, -3)}, {"r2": (0, -1, 4)}]

# option: (r1 is a function, r1 one-to-one, r2 is a function, r2 one-to-one); None = not asked
_OPTIONS = {1: (True, False, False, None), 2: (False, None, True, False), 3: (False, None, True, True), 4: (True, False, True, False)}


def _pick(facts):
    hits = [o for o, want in _OPTIONS.items() if all(w is None or w == f for w, f in zip(want, facts))]
    return hits[0] if len(hits) == 1 else None


def solve(r2=(1, -2, 0)):
    return _pick((False, False, True, r2[0] == 0 and r2[1] != 0))


def check(r2=(1, -2, 0)):
    a, b, c = r2
    grid = [Fraction(k, 4) for k in range(-40, 41)]
    r1 = {(abs(y) - 1, y) for y in grid}
    rel2 = {(x, a * x * x + b * x + c) for x in grid}

    def is_fn(rel):
        seen = {}
        return all(seen.setdefault(x, y) == y for x, y in rel)

    def one_one(rel):
        seen = {}
        return all(seen.setdefault(y, x) == x for x, y in rel)

    f1, f2 = is_fn(r1), is_fn(rel2)
    return _pick((f1, f1 and one_one(r1), f2, f2 and one_one(rel2)))
