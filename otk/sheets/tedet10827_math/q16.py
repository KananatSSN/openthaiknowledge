"""ข้อ 16 — At most 12 and at least 10 cubes.

``check`` tries all heights; f lists the heights seen from the front."""
from itertools import product

PARAMS = {'f': (2, 3, 1, 2)}
ANSWER = 22
VARIANTS = [{'f': (1, 3, 1, 2)}]


def solve(f=(2, 3, 1, 2)):
    # front row up to 2 high, back row up to 3; only the second column can be 3 high
    most = min(2, f[0]) + f[0] + min(2, f[1]) + f[1] + f[2] + f[3]
    least = f[0] + 1 + 1 + f[1] + f[2] + f[3]
    return most + least


def check(f=(2, 3, 1, 2)):
    n = []
    for a, b, c, d, u, v in product((1, 2, 3), repeat=6):
        if (max(a, u), max(b, v), c, d) == f and max(a, b, c, d) == 2 and max(u, v) == 3:
            n.append(a + b + c + d + u + v)
    return max(n) + min(n)

