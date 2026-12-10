"""ข้อ 17 — _, 614, 594, 574, 554 counts down by 20, so the first is 634 (option 4).

The sequence goes up or down by a constant step; None marks a blank. The answer is the tuple of missing terms (a single term on its own). ``solve`` takes the step from two known terms; ``check`` tries every step from −1000 to 1000 and keeps the one that fits all known terms."""

PARAMS = {'seq': [None, 614, 594, 574, 554]}
ANSWER = 634
VARIANTS = [{'seq': [None, 614, 604, 594, 584]}, {'seq': [None, 30, 45, 60, 75]}, {'seq': [None, 1000, 900, 800, 700]}]


def solve(seq=[None, 614, 594, 574, 554]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    (i0, a), (i1, b) = known[0], known[1]
    d = (b - a) // (i1 - i0)
    assert all(x == a + (i - i0) * d for i, x in known)
    miss = tuple(a + (i - i0) * d for i, x in enumerate(seq) if x is None)
    return miss[0] if len(miss) == 1 else miss


def check(seq=[None, 614, 594, 574, 554]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    for d in range(-1000, 1001):
        first = known[0][1] - known[0][0] * d
        if all(x == first + i * d for i, x in known):
            miss = tuple(first + i * d for i, x in enumerate(seq) if x is None)
            return miss[0] if len(miss) == 1 else miss
    return None
