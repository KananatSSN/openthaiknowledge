"""ข้อ 16 — 85, 76, _, 58, _, 40 counts down by 9: 67 and 49 (option 3).

The sequence goes up or down by a constant step; None marks a blank. The answer is the tuple of missing terms (a single term on its own). ``solve`` takes the step from two known terms; ``check`` tries every step from −1000 to 1000 and keeps the one that fits all known terms."""

PARAMS = {'seq': [85, 76, None, 58, None, 40]}
ANSWER = (67, 49)
VARIANTS = [{'seq': [85, 77, None, 61, None, 45]}, {'seq': [10, 22, None, 46, None, 70]}, {'seq': [300, 250, None, 150, None, 50]}]


def solve(seq=[85, 76, None, 58, None, 40]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    (i0, a), (i1, b) = known[0], known[1]
    d = (b - a) // (i1 - i0)
    assert all(x == a + (i - i0) * d for i, x in known)
    miss = tuple(a + (i - i0) * d for i, x in enumerate(seq) if x is None)
    return miss[0] if len(miss) == 1 else miss


def check(seq=[85, 76, None, 58, None, 40]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    for d in range(-1000, 1001):
        first = known[0][1] - known[0][0] * d
        if all(x == first + i * d for i, x in known):
            miss = tuple(first + i * d for i, x in enumerate(seq) if x is None)
            return miss[0] if len(miss) == 1 else miss
    return None
