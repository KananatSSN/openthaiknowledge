"""ข้อ 13 — _, 175, 210, 245, 280, 315 goes up by 35, so the first is 140 (option 1).

The sequence goes up or down by a constant step; None marks a blank. The answer is the tuple of missing terms (a single term on its own). ``solve`` takes the step from two known terms; ``check`` tries every step from −1000 to 1000 and keeps the one that fits all known terms."""

PARAMS = {'seq': [None, 175, 210, 245, 280, 315]}
ANSWER = 140
VARIANTS = [{'seq': [None, 175, 200, 225, 250, 275]}, {'seq': [None, 90, 80, 70, 60, 50]}, {'seq': [None, 21, 33, 45, 57, 69]}]


def solve(seq=[None, 175, 210, 245, 280, 315]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    (i0, a), (i1, b) = known[0], known[1]
    d = (b - a) // (i1 - i0)
    assert all(x == a + (i - i0) * d for i, x in known)
    miss = tuple(a + (i - i0) * d for i, x in enumerate(seq) if x is None)
    return miss[0] if len(miss) == 1 else miss


def check(seq=[None, 175, 210, 245, 280, 315]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    for d in range(-1000, 1001):
        first = known[0][1] - known[0][0] * d
        if all(x == first + i * d for i, x in known):
            miss = tuple(first + i * d for i, x in enumerate(seq) if x is None)
            return miss[0] if len(miss) == 1 else miss
    return None
