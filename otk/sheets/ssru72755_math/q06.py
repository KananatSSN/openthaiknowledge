"""ข้อ 1.6 — the units of Z[√−d] (d = 2): N(a + b√−d) = a² + db² must be 1, so ±1.

The answer is the units as (a, b). ``solve`` solves a² + db² = 1; ``check`` searches a box for elements with an inverse in the box.
"""

PARAMS = {"d": 2}
ANSWER = ((-1, 0), (1, 0))
VARIANTS = [{"d": 5}, {"d": 3}, {"d": 7}]


def solve(d=2):
    return tuple(sorted((a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a * a + d * b * b == 1))


def check(d=2):
    box = [(a, b) for a in range(-4, 5) for b in range(-4, 5)]

    def mul(x, y):
        return (x[0] * y[0] - d * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    return tuple(sorted(x for x in box if any(mul(x, y) == (1, 0) for y in box)))
