"""ข้อ 20 — 150° (90° + 60°) and 15°.

``check`` lists all sums and differences; t is the second set square."""
PARAMS = {'t': (60, 30, 90)}
ANSWER = 135
VARIANTS = [{'t': (70, 20, 90)}]


def solve(t=(60, 30, 90)):
    first = (45, 45, 90)
    large = max(a + b for a in first for b in t if 90 < a + b < 180)
    small = min(abs(a - b) for a in first for b in t if 0 < abs(a - b) < 90)
    return large - small


def check(t=(60, 30, 90)):
    sums, gaps = set(), set()
    for a in (45, 90):
        for b in t:
            sums.add(a + b)
            gaps.add(max(a, b) - min(a, b))
    large = next(v for v in range(179, 90, -1) if v in sums)
    small = next(v for v in range(1, 90) if v in gaps)
    return large - small

