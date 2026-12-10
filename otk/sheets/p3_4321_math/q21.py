"""ข้อ 21 — 125, 150, 175, _, 225, _, _, _ goes up by 25: 200, 250, 275, 300.

The sequence goes up or down by a constant step; None marks a blank. The answer is the tuple of missing terms (a single term on its own). ``solve`` takes the step from two known terms; ``check`` tries every step from −1000 to 1000 and keeps the one that fits all known terms."""

PARAMS = {'seq': [125, 150, 175, None, 225, None, None, None]}
ANSWER = (200, 250, 275, 300)
VARIANTS = [{'seq': [125, 175, 225, None, 325, None, None, None]}, {'seq': [900, 890, 880, None, 860, None, None, None]}, {'seq': [7, 14, 21, None, 35, None, None, None]}]


def solve(seq=[125, 150, 175, None, 225, None, None, None]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    (i0, a), (i1, b) = known[0], known[1]
    d = (b - a) // (i1 - i0)
    assert all(x == a + (i - i0) * d for i, x in known)
    miss = tuple(a + (i - i0) * d for i, x in enumerate(seq) if x is None)
    return miss[0] if len(miss) == 1 else miss


def check(seq=[125, 150, 175, None, 225, None, None, None]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    for d in range(-1000, 1001):
        first = known[0][1] - known[0][0] * d
        if all(x == first + i * d for i, x in known):
            miss = tuple(first + i * d for i, x in enumerate(seq) if x is None)
            return miss[0] if len(miss) == 1 else miss
    return None
