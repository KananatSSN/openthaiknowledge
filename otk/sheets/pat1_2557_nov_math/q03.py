"""ข้อ 3 — sin 3B = 2 sin B gives sin B = ½: B = 30°, A = 90°, C = 60°. k = a/c = 2/√3 is not a root of
(x − 3)(3x² − 1): only ก.

a = ``ratio`` · b and ``poly`` holds the cubic's coefficients. ``check`` finds B by bisection on the law of sines."""
import math

PARAMS = {'ratio': 2, 'poly': (3, -9, -1, 3)}
ANSWER = 'ก'
VARIANTS = [{'poly': (3, -9, -4, 12)}, {'ratio': 1.5}, {'ratio': 2.5}]


def verdict(A, k, poly):
    value = ((poly[0] * k + poly[1]) * k + poly[2]) * k + poly[3]
    return ('ก' if abs(A - math.pi / 2) < 1e-7 else '') + ('ข' if abs(value) < 1e-6 else '') or 'ไม่มี'


def solve(ratio, poly):
    B = math.asin(math.sqrt((3 - ratio) / 4))
    return verdict(3 * B, math.sin(3 * B) / math.sin(4 * B), poly)


def check(ratio, poly):
    lo, hi = 1e-6, math.pi / 4 - 1e-9                    # A + B < 180°
    for _ in range(100):
        B = (lo + hi) / 2
        lo, hi = (B, hi) if math.sin(3 * B) / math.sin(B) > ratio else (lo, B)
    b, a = 1.0, ratio
    C = math.pi - 4 * lo
    c = math.sqrt(a * a + b * b - 2 * a * b * math.cos(C))
    A = math.acos((b * b + c * c - a * a) / (2 * b * c))
    return verdict(A, a / c, poly)
