"""ข้อ 16 — a² + b² > c² says nothing about the angles opposite a and b. The answer is the option number.

``check`` tests the statements on all triangles with small sides; order lists the statements."""
from itertools import product

PARAMS = {'order': ('right', 'acute', 'obtuse', 'sides', 'hypotenuse')}
ANSWER = 2
VARIANTS = [{'order': ('acute', 'right', 'obtuse', 'sides', 'hypotenuse')}]


def solve(order=('right', 'acute', 'obtuse', 'sides', 'hypotenuse')):
    return order.index('acute') + 1


def check(order=('right', 'acute', 'obtuse', 'sides', 'hypotenuse')):
    bad = set()
    for a, b, c in product(range(1, 16), repeat=3):
        s = sorted((a, b, c))
        if s[0] + s[1] <= s[2]:
            continue
        kind = s[0] ** 2 + s[1] ** 2 - s[2] ** 2             # 0 right, > 0 acute, < 0 obtuse
        t = a * a + b * b - c * c
        if t == 0 and kind != 0:
            bad.add('right')
        if t > 0 and kind <= 0:
            bad.add('acute')
        if t < 0 and kind >= 0:
            bad.add('obtuse')
        if c > b > a and not a + b > c > b - a:
            bad.add('sides')
        if kind == 0 and b == s[2] and a * a + c * c != b * b:
            bad.add('hypotenuse')
    return order.index(bad.pop()) + 1 if len(bad) == 1 else None

