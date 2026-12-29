"""ข้อ 7 — The middle of 3 is x² + y², equal to the right side and at least 2xy. z = 0, n < 0 and x near 3 break the others.

``check`` hunts for counterexamples."""
PARAMS = {'nonzero': False}                     # z ≠ 0
ANSWER = '3'
VARIANTS = [{'nonzero': True}]


def solve(nonzero=False):
    return '1, 3' if nonzero else '3'


def check(nonzero=False):
    V = [k / 2 for k in range(-8, 9)]
    Z = [z for z in V if z or not nonzero]
    one = all(x * z < y * z or x * z > y * z for x in V for y in V for z in Z if x < y)
    two = all((x - 1) ** n <= (y - 1) ** n + 1e-12 for x in V for y in V for n in range(-3, 4) if 1 < x <= y)
    three = all(2 * x * y <= ((x + y) ** 2 + (x - y) ** 2) / 2 <= (x + y) ** 2 - 2 * x * y for x in V for y in V)
    four = all(1 / 2 < 2 ** x < 8 - 1 / 8 for x in (-1 + k / 100 for k in range(1, 400)))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
