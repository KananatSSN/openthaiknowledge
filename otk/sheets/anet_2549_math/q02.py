"""ข้อ 2 — (xy)ʸ = xʸyʸ = yˣyʸ = y^(x + y), not x^(x + y): choice 3 is wrong. The others follow from xʸ = yˣ.

``base`` is the base on the right of choice 3 and ``sign`` the sign in the exponent of choice 4. The answer lists the wrong choices. ``check``
puts in x = 2, y = 4 and x = √3, y = 3√3."""
import math

PARAMS = {'base': 'x', 'sign': '-'}
ANSWER = (3,)
VARIANTS = [{'base': 'y'}, {'sign': '+'}, {'base': 'y', 'sign': '+'}]


def solve(base, sign):
    return tuple(i for i, w in ((3, base != 'y'), (4, sign != '-')) if w)


def check(base, sign):
    wrong = set()
    for x, y in ((2, 4), (math.sqrt(3), 3 * math.sqrt(3))):
        assert abs(x ** y - y ** x) < 1e-9 * x ** y
        sides = ((y ** (x / y), x), (x ** (y / x), y), ((x * y) ** y, {'x': x, 'y': y}[base] ** (x + y)),
                 ((x / y) ** y, y ** (x - y if sign == '-' else x + y)))
        wrong |= {i for i, (u, v) in enumerate(sides, 1) if abs(u - v) > 1e-9 * abs(u)}
    return tuple(sorted(wrong))
