"""ข้อ 19 — 154 cm and 87 cm.

``check`` places the points on the road; c is the distance from A to C in centimetres."""
PARAMS = {'c': 298}
ANSWER = 67
VARIANTS = [{'c': 288}]


def solve(c=298):
    return (c + 356 - 500) - (443 - 356)


def check(c=298):
    at = {'A': 0, 'C': c, 'D': 500}
    at['B'] = at['D'] - 356
    at['E'] = at['B'] + 443
    return (at['C'] - at['B']) - (at['E'] - at['D'])

