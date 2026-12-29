"""ข้อ 2 — 25a = 4b² needs 5 | b, so b = 5, a = 4 and the least sum is 9.

a : b = 4b : c. ``check`` searches a and b."""

PARAMS = {'c': 25}
ANSWER = 9
VARIANTS = [{'c': 9}, {'c': 49}, {'c': 18}]


def solve(c=25):
    b = next(b for b in range(1, c + 1) if 4 * b * b % c == 0)
    return 4 * b * b // c + b


def check(c=25):
    return min(a + b for b in range(1, 3 * c) for a in range(1, 3 * c) if a * c == 4 * b * b)
