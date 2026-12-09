"""ข้อ 12 — A inside B, C overlapping A and partly outside B; shaded: A outside C, and C inside B outside A. That is
(A ∩ C′) ∪ (A′ ∩ B ∩ C), option 1.

The answer is the option matching the shaded regions. ``solve`` compares regions as membership triples (A ⊂ B); ``check`` draws the
circles and compares at grid points.
"""

PARAMS = {"shade": ((1, 1, 0), (0, 1, 1))}
ANSWER = 1
VARIANTS = [{"shade": ((1, 1, 0), (0, 1, 1), (0, 1, 0))}, {"shade": ((0, 1, 1), (0, 0, 1), (1, 1, 0))}, {"shade": ((0, 1, 0), (0, 1, 1), (1, 1, 0))}]

# terms over (A, B, C): 1 = in, 0 = out, None = any
_OPTIONS = {1: ((1, None, 0), (0, 1, 1)), 2: ((None, 1, 0), (0, 1, 1)), 3: ((0, None, 1), (1, 1, 0)), 4: ((0, 1, None), (1, 1, 0))}


def _covers(term, m):
    return all(t is None or t == v for t, v in zip(term, m))


def _pick(hits):
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(shade=((1, 1, 0), (0, 1, 1))):
    regions = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if not (a and not b)]
    want = {m for m in regions if m in shade}
    return _pick([o for o, terms in _OPTIONS.items() if {m for m in regions if any(_covers(t, m) for t in terms)} == want])


def check(shade=((1, 1, 0), (0, 1, 1))):
    circ = {"A": (-1.5, 0.0, 2.0), "B": (0.0, 0.0, 5.0), "C": (3.0, 0.0, 3.0)}
    inside = lambda k, x, y: (x - circ[k][0]) ** 2 + (y - circ[k][1]) ** 2 < circ[k][2] ** 2
    pts = [(i / 10 + 0.013, j / 10 + 0.017) for i in range(-70, 71) for j in range(-70, 71)]
    ms = [tuple(int(inside(k, x, y)) for k in "ABC") for x, y in pts]
    return _pick([o for o, terms in _OPTIONS.items() if all((m in shade) == any(_covers(t, m) for t in terms) for m in ms)])
