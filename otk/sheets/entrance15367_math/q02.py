"""ข้อ 2 — 7x − 12 = 23 gives x = 5, and −(2xy + 4) = −44 gives y = 4.

``check`` tries whole x and y in the two small determinants."""
PARAMS = {'minor': 23, 'cof': -44}
ANSWER = 9
VARIANTS = [{'minor': 2}, {'cof': -14}]


def solve(minor=23, cof=-44):
    x = (minor + 12) / 7
    return x + (-cof - 4) / (2 * x)


def check(minor=23, cof=-44):
    found = [x + y for x in range(-30, 31) for y in range(-30, 31)
             if x * 7 - 6 * 2 == minor and -(x * 2 * y - (-1) * 4) == cof]
    out, = found
    return out
