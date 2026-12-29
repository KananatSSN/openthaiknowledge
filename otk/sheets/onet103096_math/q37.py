"""ข้อ 37 — 27^(2/3) = 3², so |x − 4| = 2 and x = 2 or 6, with sum 8.

``check`` tries whole numbers."""

PARAMS = {'c': 4, 'base': 27}
ANSWER = 8
VARIANTS = [{'c': 7}, {'c': -3}, {'c': 5, 'base': 729}]


def solve(c=4, base=27):
    return 2 * c


def check(c=4, base=27):
    roots = [x for x in range(-50, 51) if 3 ** (3 * abs(x - c)) == base ** 2]
    assert len(roots) == 2
    return sum(roots)
