"""ข้อ 27 — 3x − 2y = 10 and −5x + 3y = 7 give x = −44, y = −71.

``check`` tries whole x."""
PARAMS = {'p': 10, 'q': 7}
ANSWER = -115
VARIANTS = [{'p': 1}, {'q': -7}]


def solve(p=10, q=7):
    # Cramer's rule: the determinant is −1
    return -(3 * p + 2 * q) - (3 * q + 5 * p)


def check(p=10, q=7):
    out, = [x + y for x in range(-200, 201) for y in ((3 * x - p) / 2,) if x * -5 - (-3) * y == q]
    return out
