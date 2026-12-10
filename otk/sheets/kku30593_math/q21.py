"""ข้อ 21 — x³ − 3x² + 7x − 5 = (x − 1)(x² − 2x + 5): roots 1 and 1 ± 2i.

The answer is the roots (real, then a ± bi as (a, b)). ``solve`` divides out x − 1; ``check`` tests each option's roots."""

PARAMS = {'coef': (1, -3, 7, -5)}
ANSWER = (1, (1, 2))
VARIANTS = [{'coef': (1, -3, 4, -2)}, {'coef': (1, -5, 9, -5)}, {'coef': (1, -1, 9, -9)}]


def solve(coef=(1, -3, 7, -5)):
    import math
    a, b, c, d = coef
    q = [a, b + a, c + b + a]                    # divide by x − 1
    assert q[2] + d == 0
    re = -q[1] / (2 * q[0])
    im = math.sqrt(4 * q[0] * q[2] - q[1] ** 2) / (2 * q[0])
    return (1, (round(re), round(im)))


def check(coef=(1, -3, 7, -5)):
    p = lambda z: sum(k * z ** (3 - i) for i, k in enumerate(coef))
    for re in range(-5, 6):
        for im in range(1, 6):
            if abs(p(complex(re, im))) < 1e-9 and abs(p(1)) < 1e-9:
                return (1, (re, im))
    return None
