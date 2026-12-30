"""ข้อ 9 — B 456, A 466, D 476, C 356.

``check`` uses the steps only; k lists both left numbers and d is the lower one."""
PARAMS = {'k': (467, 451), 'd': 372}
ANSWER = 90
VARIANTS = [{'d': 402}]


def solve(k=(467, 451), d=372):
    b = k[1] + (472 - k[0])
    a, r, c = b + (482 - 472), b + (492 - 472), b - (472 - d)
    return (a + b) - (c + r)


def check(k=(467, 451), d=372):
    shift = k[0] - k[1]
    a, b, r, c = (v - shift for v in (482, 472, 492, d))
    return a - r + b - c

