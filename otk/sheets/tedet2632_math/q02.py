"""ข้อ 2 — The smallest number comes first.

``check`` sorts the tickets; c lists them."""
PARAMS = {'c': (703, 693, 699, 696, 711, 882, 682)}
ANSWER = 682
VARIANTS = [{'c': (703, 693, 699, 696, 711, 882, 782)}]


def solve(c=(703, 693, 699, 696, 711, 882, 682)):
    return min(c)


def check(c=(703, 693, 699, 696, 711, 882, 682)):
    return next(a for a in c if all(a <= b for b in c))

