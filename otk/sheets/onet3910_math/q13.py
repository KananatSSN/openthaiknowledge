"""ข้อ 13 — (60 − 6) · 3/2 = 81.

``check`` fills with half-metre cubes; c is the length of the cut corner."""
PARAMS = {'c': 3}
ANSWER = 81
VARIANTS = [{'c': 4}]


def solve(c=3):
    return (60 - 2 * c) * 3 / 2


def check(c=3):
    return sum(not (x < 4 and y >= 20 - 2 * c) for x in range(12) for y in range(20) for z in range(3)) / 8

