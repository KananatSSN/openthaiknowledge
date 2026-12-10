"""ข้อ 12 — 48, 65, _, 99, 116, _ goes up by 17: 82 and 133 (option 4).

The sequence goes up or down by a constant step; None marks a blank. The answer is the tuple of missing terms (a single term on its own). ``solve`` takes the step from two known terms; ``check`` tries every step from −1000 to 1000 and keeps the one that fits all known terms."""

PARAMS = {'seq': [48, 65, None, 99, 116, None]}
ANSWER = (82, 133)
VARIANTS = [{'seq': [48, 66, None, 102, 120, None]}, {'seq': [200, 185, None, 155, 140, None]}, {'seq': [3, 10, None, 24, 31, None]}]


def solve(seq=[48, 65, None, 99, 116, None]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    (i0, a), (i1, b) = known[0], known[1]
    d = (b - a) // (i1 - i0)
    assert all(x == a + (i - i0) * d for i, x in known)
    miss = tuple(a + (i - i0) * d for i, x in enumerate(seq) if x is None)
    return miss[0] if len(miss) == 1 else miss


def check(seq=[48, 65, None, 99, 116, None]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    for d in range(-1000, 1001):
        first = known[0][1] - known[0][0] * d
        if all(x == first + i * d for i, x in known):
            miss = tuple(first + i * d for i, x in enumerate(seq) if x is None)
            return miss[0] if len(miss) == 1 else miss
    return None
