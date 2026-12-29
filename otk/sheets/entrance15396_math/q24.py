"""ข้อ 24 — det A ≠ 0 lets A be cancelled from AB = AC. BA is not AB, and I is [[1, 0], [0, 1]].

``check`` tests small matrices."""
from itertools import product

PARAMS = {'cond': 'negative'}                   # det A < 0, or no condition
ANSWER = '4'
VARIANTS = [{'cond': 'none'}]


def solve(cond='negative'):
    return '4' if cond == 'negative' else 'ไม่มี'


def check(cond='negative'):
    M = list(product((-1, 0, 1), repeat=4))

    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def add(p, q):
        return tuple(x + y for x, y in zip(p, q))
    z = (0, 0, 0, 0)
    one = all(add(mul(a, b), mul(a, c)) == mul(add(b, c), a) for a in M[::7] for b in M[::7] for c in M[::7])
    two = all(a == z or b == z for a in M for b in M if mul(a, b) == z)
    three = all(mul(a, (1, 1, 1, 1)) == a for a in M)
    four = all(len({mul(a, b) for b in M}) == len(M) for a in M if cond == 'none' or a[0] * a[3] - a[1] * a[2] < 0)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or 'ไม่มี'
