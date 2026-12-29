"""ข้อ 66 — The angles in the segments make ∠ACB = 72° and ∠CAB = 53°, so x = 55°.

The figure's tangents are at A and C (the text says A and B). ``check`` works with arcs."""

PARAMS = {'a': 72, 'c': 53}
ANSWER = 55
VARIANTS = [{'a': 60}, {'c': 48}, {'a': 81, 'c': 64}]


def solve(a=72, c=53):
    return 180 - a - c


def check(a=72, c=53):
    ab, bc = 2 * a, 2 * c
    return (360 - ab - bc) / 2
