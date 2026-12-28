"""ข้อ 63 — ∠BAD = ∠BCD = 25°, so ∠ABC = 25 + 38 = 63° and x = 63 + 25 = 88°.

``check`` works with arcs AC and BD."""

PARAMS = {'e': 38, 'c': 25}
ANSWER = 88
VARIANTS = [{'e': 30}, {'c': 20}, {'e': 44, 'c': 28}]


def solve(e=38, c=25):
    return (c + e) + c


def check(e=38, c=25):
    bd = 2 * c
    ac = 2 * e + bd                              # an outside angle is half the difference of the arcs
    return (ac + bd) / 2
