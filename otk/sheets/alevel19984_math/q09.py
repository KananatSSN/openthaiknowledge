"""ข้อ 9 — det B = −2 det A and det C = −3 det A, while B + C has two equal rows, so only ค always holds.

``k`` and ``m`` are the 2 and −3 of the last rows. ``check`` tries sample matrices."""

PARAMS = {'k': 2, 'm': -3}
ANSWER = 'ค'
VARIANTS = [{'k': -2}, {'m': 1}, {'k': -2, 'm': 1}]


def solve(k=2, m=-3):
    return ', '.join(o for o, t in (('ก', -k == 2), ('ข', m == 1), ('ค', True)) if t)


def check(k=2, m=-3):
    def det(M):
        (a, b, c), (d, e, f), (g, h, i) = M
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    ok = {'ก': True, 'ข': True, 'ค': True}
    for a, b, c in (((1, 2, 0), (3, 5, 1), (2, -1, 4)), ((2, 0, 1), (1, 1, 1), (0, 3, -2)),
                    ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
        A = (a, b, c)
        B = (b, a, tuple(k * t for t in c))
        C = (a, b, tuple(s + m * t for s, t in zip(a, c)))
        ok['ก'] &= det(B) == 2 * det(A)
        ok['ข'] &= det(C) == det(A)
        ok['ค'] &= det([[s + t for s, t in zip(u, v)] for u, v in zip(B, C)]) == 0
    return ', '.join(o for o, t in ok.items() if t)
