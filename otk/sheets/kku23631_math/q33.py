"""ข้อ 33 — A inside B, C across B's right edge and over part of A; the shading is B outside A and C, and A inside C: (A ∩ C) ∪
(B ∩ A′ ∩ C′), option 1.

The answer is the option matching the shaded regions. ``solve`` compares each option's regions (as membership triples, with A ⊂ B);
``check`` draws the circles and compares at grid points.
"""

PARAMS = {"shade": ((1, 1, 1), (0, 1, 0))}
ANSWER = 1
VARIANTS = [{"shade": ((1, 1, 0), (0, 1, 0))}, {"shade": ((1, 1, 1), (0, 1, 1))}, {"shade": ((1, 1, 0), (0, 1, 1))}]

# terms: (A, B, C) with 1 = in, 0 = out, None = any
_OPTIONS = {1: ((1, None, 1), (0, 1, 0)), 2: ((1, None, 1), (0, 1, 1)), 3: ((1, None, 0), (0, 1, 0)), 4: ((1, None, 0), (0, 1, 1))}


def _covers(term, m):
    return all(t is None or t == v for t, v in zip(term, m))


def solve(shade=((1, 1, 1), (0, 1, 0))):
    regions = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if not (a and not b)]
    want = {m for m in regions if m in shade}
    hits = [o for o, terms in _OPTIONS.items() if {m for m in regions if any(_covers(t, m) for t in terms)} == want]
    return hits[0] if len(hits) == 1 else None


def check(shade=((1, 1, 1), (0, 1, 0))):
    circ = {"A": (-1.5, 0.0, 2.0), "B": (0.0, 0.0, 5.0), "C": (3.0, 0.0, 3.0)}
    inside = lambda k, x, y: (x - circ[k][0]) ** 2 + (y - circ[k][1]) ** 2 < circ[k][2] ** 2
    hits = []
    for o, terms in _OPTIONS.items():
        ok = True
        for i in range(-70, 71):
            for j in range(-70, 71):
                x, y = i / 10 + 0.013, j / 10 + 0.017
                m = tuple(int(inside(k, x, y)) for k in "ABC")
                if (m in shade) != any(_covers(t, m) for t in terms):
                    ok = False
        if ok:
            hits.append(o)
    return hits[0] if len(hits) == 1 else None
