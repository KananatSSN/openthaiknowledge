"""ข้อ 6 — up 3/5, down 2/3 of that (to 1/5), up 5/8 of the 4/5 left (to 7/10): 3/10 of the stairs is 27, so 90 steps.

The answer is the steps. ``check`` tries staircases."""

from fractions import Fraction

PARAMS = {'up1': (3, 5), 'down': (2, 3), 'up2': (5, 8), 'left': 27}
ANSWER = 90
VARIANTS = [{'left': 36}, {'up2': (3, 8)}, {'left': 18}]


def solve(up1=(3, 5), down=(2, 3), up2=(5, 8), left=27):
    p = Fraction(*up1)
    p -= p * Fraction(*down)
    p += (1 - p) * Fraction(*up2)
    v = left / (1 - p)
    return int(v) if v.denominator == 1 else float(v)


def check(up1=(3, 5), down=(2, 3), up2=(5, 8), left=27):
    for N in range(1, 10 ** 5):
        x = Fraction(N * up1[0], up1[1])
        x -= x * down[0] / down[1]
        x += (N - x) * up2[0] / up2[1]
        if N - x == left:
            return N
    return None
