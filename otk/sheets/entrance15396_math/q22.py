"""ข้อ 22 — (2 + 3a)² = 5(4 + a²) with 2 + 3a > 0 gives a = 1, which is not more than 2. 3 is Pythagoras' rule.

``check`` bisects for a and tests the others with numbers."""
from math import acos, hypot, pi, sqrt

PARAMS = {'bound': 2}                           # "a is more than …"
ANSWER = '2'
VARIANTS = [{'bound': 0}]


def solve(bound=2):
    return '2' if 1 <= bound else 'ไม่มี'


def check(bound=2):
    one = 2 * -3 + 2 * 3 == 0 and abs(2 * 3 - 2 * -3) / 2 == 6
    r = []

    def g(a):
        return acos((2 + 3 * a) / (hypot(2, a) * sqrt(10))) - pi / 4
    for k in range(-400, 400):
        u, v = (k + 0.3) / 20, (k + 1.3) / 20
        if g(u) * g(v) < 0:
            for _ in range(80):
                m = (u + v) / 2
                u, v = (u, m) if g(u) * g(m) <= 0 else (m, v)
            r.append(u)
    three = all((a - b * k) ** 2 + (b + a * k) ** 2 == a * a + b * b + (b * k) ** 2 + (a * k) ** 2
                for a in range(-3, 4) for b in range(-3, 4) for k in (-2, 1, 3))
    x = 2 - 1
    t = (one, all(a > bound for a in r), three, x * x + (4 - x) ** 2 == 9 + 1)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
