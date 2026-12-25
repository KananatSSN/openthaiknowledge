"""ข้อ 14 — with a and b the two tangents, z − w = i(a − b)/(1 + ab) = i·tan 15° = (2 − √3)i.

``p`` and ``q`` are the angles. The answer is (real part, imaginary part). ``check`` goes round the two equations until they settle."""
import math

PARAMS = {'p': 22.5, 'q': 7.5}
ANSWER = (0, 2 - math.sqrt(3))
VARIANTS = [{'p': 40, 'q': 10}, {'p': 10, 'q': 30}, {'p': 50, 'q': 5}]


def solve(p, q):
    return 0, math.tan(math.radians(p - q))


def check(p, q):
    a, b = math.tan(math.radians(p)), math.tan(math.radians(q))
    z = w = 0j
    for _ in range(300):
        z = 1j * a * (1 + w)
        w = 1j * b * (1 + z)
    return (z - w).real, (z - w).imag
