"""ข้อ 27 — 3·1 − 2·3 = −3; a may be 0; det(AB) = det A · det B; 1/(4d) is not 4/d.

``check`` computes each statement."""
from itertools import product

PARAMS = {'v1': 5}                              # the first entry of V
ANSWER = '3'
VARIANTS = [{'v1': 7}]


def solve(v1=5):
    return '1, 3' if 3 * (v1 - 4) - 2 * 3 == 3 else '3'


def check(v1=5):
    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    def det(m):
        return m[0] * m[3] - m[1] * m[2]
    M = list(product((-1, 0, 1, 2), repeat=4))
    one = 3 * dot((1, -1, -4), (v1, 0, 1)) - 2 * dot((0, 1, 2), (1, -1, 2)) == 3
    two = [a for a in range(-9, 10) if det((2, 1, a * a, a)) == 0] == [2]
    three = all(det((a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3])) != 0
                for a in M[::3] for b in M[::5] if det(a) and det(b))
    four = all(abs(1 / det([2 * x for x in a]) - 4 * (1 / det(a))) < 1e-9 for a in M if det(a))
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four), 1) if t)
