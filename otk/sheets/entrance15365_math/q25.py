"""ข้อ 25 — ก MN = BA/2 = (BC − AC)/2; ข the medians meet at a right angle only if |BC|² + |CA|² = 5|AB|², impossible with this sum.

``check`` places triangles that satisfy the condition."""
from math import sqrt

PARAMS = {'k': 5, 'swap': False}
ANSWER = 'ก'
VARIANTS = [{'swap': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(k=5, swap=False):
    # swap: ก says MN = (AC − BC)/2. With a + b = 5c and a² + b² = 5c², (a − b)² = 10c² − 25c² < 0
    return _label(not swap, 2 * k - k * k >= 0)


def check(k=5, swap=False):
    first, second = True, True
    for a in (k / 2, k / 2 + 0.2, k / 2 + 0.45):
        b = k - a                               # |BC| = a, |CA| = b, |AB| = 1
        x = (1 + b * b - a * a) / 2
        A, B, C = (0, 0), (1, 0), (x, sqrt(b * b - x * x))

        def sub(p, q):
            return q[0] - p[0], q[1] - p[1]
        M, N = ((B[0] + C[0]) / 2, C[1] / 2), (C[0] / 2, C[1] / 2)
        s = -0.5 if swap else 0.5
        said = [s * (u - v) for u, v in zip(sub(B, C), sub(A, C))]
        first = first and all(abs(u - v) < 1e-9 for u, v in zip(sub(M, N), said))
        am, bn = sub(A, M), sub(B, N)
        second = second and abs(am[0] * bn[0] + am[1] * bn[1]) < 1e-9
    return _label(first, second)
