"""ข้อ 23 — AD = 5cos²θ, AE = 5cos³θ and EF = AE sin θ = 5 sin θ cos³θ.

``check`` drops the perpendiculars with coordinates for several angles; h is AB."""
from math import cos, hypot, sin

PARAMS = {'start': 'C'}
ANSWER = '5 sin θ · cos³ θ'
VARIANTS = [{'start': 'mirror'}]


def solve(start='C'):
    # mirror: the same with BC for AC exchanges sine and cosine
    return '5 sin θ · cos³ θ' if start == 'C' else '5 sin³ θ · cos θ'


def check(start='C'):
    names = None
    for t in (0.3, 0.7, 1.1):
        s, c = sin(t), cos(t)
        A, B, C = (0, 0), (5, 0), (5 * c * c, 5 * c * s)

        def foot(p, q, r):
            dx, dy = r[0] - q[0], r[1] - q[1]
            k = ((p[0] - q[0]) * dx + (p[1] - q[1]) * dy) / (dx * dx + dy * dy)
            return q[0] + k * dx, q[1] + k * dy
        D = foot(C, A, B)
        E = foot(D, A if start == 'C' else B, C)
        F = foot(E, A, B)
        v = hypot(E[0] - F[0], E[1] - F[1])
        options = {'5 sin⁴ θ': s ** 4, '5 cos⁴ θ': c ** 4, '5 sin³ θ · cos θ': s ** 3 * c, '5 sin² θ · cos² θ': (s * c) ** 2,
                   '5 sin θ · cos³ θ': s * c ** 3}
        good = {n for n, w in options.items() if abs(5 * w - v) < 1e-9}
        names = good if names is None else names & good
    return ', '.join(names)
