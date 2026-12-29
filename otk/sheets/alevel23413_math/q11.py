"""ข้อ 11 — A constant sequence of 6s is arithmetic (d = 0) and geometric (r = 1), but a₆/a₅ = 1, not 6.

The answer is the number of the wrong option. ``check`` tests the first terms."""

PARAMS = {'value': 6}
ANSWER = '5'
VARIANTS = [{'value': 1}, {'value': 5}, {'value': 12}]


def solve(value=6):
    true = (True, True, value ** 2 == 36, 2 * value == 12, value == 1)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t)


def check(value=6):
    a = [None] + [value] * 10
    true = (len({y - x for x, y in zip(a[1:], a[2:])}) == 1, all(x * z == y * y for x, y, z in zip(a[1:], a[2:], a[3:])),
            a[1] * a[4] == 36, a[4] + a[6] == 12, a[6] / a[5] == 6)
    if value == 1:                               # option 5 compares with the common value 1 here
        true = true[:4] + (a[6] / a[5] == value,)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t)
