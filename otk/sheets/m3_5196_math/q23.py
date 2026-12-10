"""ข้อ 23 — x² − 10x + 21 = (x − 3)(x − 7), so 3 and 7 (option 4).

The answer is the sorted roots of x² + bx + c. ``check`` tries integers."""

PARAMS = {'b': -10, 'c': 21}
ANSWER = (3, 7)
VARIANTS = [{'c': 16}, {'b': -6, 'c': -16}, {'b': 2, 'c': -35}]


def solve(b=-10, c=21):
    import math
    d = b * b - 4 * c
    r = math.isqrt(d)
    assert r * r == d
    return tuple(sorted(((-b - r) // 2, (-b + r) // 2)))


def check(b=-10, c=21):
    return tuple(sorted({x for x in range(-500, 501) if x * x + b * x + c == 0}))
