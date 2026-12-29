"""ข้อ 10 — 1/z runs through the same ten roots, so A = B.

``check`` tests each statement with the roots themselves."""
from cmath import exp, pi

PARAMS = {'q': 1}                               # x³ + qx² + ax + b
ANSWER = '3'
VARIANTS = [{'q': 2}]


def solve(q=1):
    return '3' if q == 1 else '3, 4'            # a = 4 and b = 4q


def check(q=1):
    four = 1
    for r in (1, -1, 1j, -1j):
        four *= r
    z = 3 + 3j
    assert z * z - 6 * z + 18 == 0
    A = [exp(2j * pi * k / 10) for k in range(10)]
    same = all(any(abs(1 / z - w) < 1e-9 for w in A) for z in A)
    w = 2j
    a, b = next((a, b) for a in range(-20, 21) for b in range(-20, 21) if w ** 3 + q * w * w + a * w + b == 0)
    return ', '.join(str(i) for i, t in enumerate((four == -1, z * z.conjugate() == 18, not same, a == b), 1) if not t)
