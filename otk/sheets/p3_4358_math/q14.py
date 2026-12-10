"""ข้อ 14 — 187, 179, 171, 163, 155 counts down by 8, so next is 147 (option 2).

The sequence goes up or down by a constant step; None marks a blank. The answer is the tuple of missing terms (a single term on its own). ``solve`` takes the step from two known terms; ``check`` tries every step from −1000 to 1000 and keeps the one that fits all known terms."""

PARAMS = {'seq': [187, 179, 171, 163, 155, None]}
ANSWER = 147
VARIANTS = [{'seq': [187, 180, 173, 166, 159, None]}, {'seq': [50, 58, 66, 74, 82, None]}, {'seq': [1000, 975, 950, 925, 900, None]}]


def solve(seq=[187, 179, 171, 163, 155, None]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    (i0, a), (i1, b) = known[0], known[1]
    d = (b - a) // (i1 - i0)
    assert all(x == a + (i - i0) * d for i, x in known)
    miss = tuple(a + (i - i0) * d for i, x in enumerate(seq) if x is None)
    return miss[0] if len(miss) == 1 else miss


def check(seq=[187, 179, 171, 163, 155, None]):
    known = [(i, x) for i, x in enumerate(seq) if x is not None]
    for d in range(-1000, 1001):
        first = known[0][1] - known[0][0] * d
        if all(x == first + i * d for i, x in known):
            miss = tuple(first + i * d for i, x in enumerate(seq) if x is None)
            return miss[0] if len(miss) == 1 else miss
    return None
