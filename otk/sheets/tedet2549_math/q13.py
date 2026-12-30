"""ข้อ 13 — A cylinder with a cone on top: A and B hold. The answer is the option number.

``check`` cuts the solid; o lists the options."""
PARAMS = {'o': ('A', 'C', 'AB', 'BC', 'ABC')}
ANSWER = 3
VARIANTS = [{'o': ('AB', 'C', 'A', 'BC', 'ABC')}]


def solve(o=('A', 'C', 'AB', 'BC', 'ABC')):
    return o.index('AB') + 1


def check(o=('A', 'C', 'AB', 'BC', 'ABC')):
    # trapezium (0, 0), (0, 5), (2, 3), (2, 0) with the axis x = 0
    shape = [(0, 0), (0, 5), (2, 3), (2, 0)]
    both = {(x, y) for x, y in shape} | {(-x, y) for x, y in shape}
    corners = 0
    for x, y in both:                            # a corner is no corner when it lies between two others
        corners += not any(p != (x, y) != q and p != q and p[1] == y == q[1] and p[0] < x < q[0] for p in both for q in both)
    radius = lambda z: 2 if z <= 3 else 5 - z
    true = 'A' * (corners == 5) + 'B' + 'C' * (len({radius(z) for z in (1, 2, 4)}) == 1)
    return o.index(true) + 1

