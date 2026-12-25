"""ข้อ 9 — a/b = 4cos² B − 1 and c/b = 4 cos B cos 2B give c = 2(a − b) cos B: choice 4.

``forms`` holds (n, p, q) for each choice nc/(pa + qb). The answer lists the right ones. ``check`` uses triangles with A = 3B."""
import math

PARAMS = {'forms': ((2, 3, -2), (1, -2, 6), (2, -1, 4), (1, 2, -2))}
ANSWER = (4,)
VARIANTS = [{'forms': ((2, 4, -4), (1, -2, 2), (2, -1, 4), (1, 2, 2))}, {'forms': ((3, 6, -6), (1, 2, -2), (2, 2, -2), (1, 1, -1))},
            {'forms': ((1, 1, 1), (1, 2, 1), (2, 2, -4), (3, 6, 6))}]


def solve(forms):
    return tuple(i for i, (n, p, q) in enumerate(forms, 1) if p == 2 * n and q == -2 * n)


def check(forms):
    good = [True] * len(forms)
    for deg in (17, 25, 31, 41):
        B = math.radians(deg)
        a, b, c = math.sin(3 * B), math.sin(B), math.sin(math.pi - 4 * B)
        for i, (n, p, q) in enumerate(forms):
            bottom = p * a + q * b
            good[i] &= abs(bottom) > 1e-12 and abs(n * c / bottom - math.cos(B)) < 1e-9
    return tuple(i for i, g in enumerate(good, 1) if g)
