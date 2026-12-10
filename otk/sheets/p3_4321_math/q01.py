"""ข้อ 1 — 2,398, _, 2,406, 2,410, _, 2,418 goes up by 4, so the blanks are 2,402 and 2,414 (option 3).

The sequence goes up or down by a constant step; None marks a blank. The answer is the tuple of missing terms (a single term on its own). ``solve`` takes the step from two known terms; ``check`` tries every step from −1000 to 1000 and keeps the one that fits all known terms."""

PARAMS = {'seq': [2398, None, 2406, 2410, None, 2418]}
ANSWER = (2402, 2414)
VARIANTS = [{'seq': [2398, None, 2408, 2413, None, 2423]}, {'seq': [5000, None, 4980, 4970, None, 4950]}, {'seq': [120, None, 140, 150, None, 170]}]


def solve(seq=[2398, None, 2406, 2410, None, 2418]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    (i0, a), (i1, b) = known[0], known[1]
    d = (b - a) // (i1 - i0)
    assert all(x == a + (i - i0) * d for i, x in known)
    miss = tuple(a + (i - i0) * d for i, x in enumerate(seq) if x is None)
    return miss[0] if len(miss) == 1 else miss


def check(seq=[2398, None, 2406, 2410, None, 2418]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    for d in range(-1000, 1001):
        first = known[0][1] - known[0][0] * d
        if all(x == first + i * d for i, x in known):
            miss = tuple(first + i * d for i, x in enumerate(seq) if x is None)
            return miss[0] if len(miss) == 1 else miss
    return None
