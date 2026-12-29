"""ข้อ 51 — 13² + 14² ≠ 15², and an isosceles right triangle is 1 : 1 : √2, not 1 : 1 : 2.

Both statements are false as printed (with √2 the second would be true). The first triangle has sides
``sides``; the answer lists the true statements. ``check`` uses the cosine rule."""

PARAMS = {'sides': (13, 14, 15)}
ANSWER = 'ไม่มี'
VARIANTS = [{'sides': (9, 12, 15)}, {'sides': (7, 8, 9)}, {'sides': (5, 12, 13)}]


def solve(sides=(13, 14, 15)):
    a, b, c = sorted(sides)
    first, second = a * a + b * b == c * c, 1 + 1 == 2 ** 2
    return ', '.join(k for k, t in (('i', first), ('ii', second)) if t) or 'ไม่มี'


def check(sides=(13, 14, 15)):
    def largest_cos(p, q, r):
        return (p * p + q * q - r * r) / (2 * p * q)

    first = abs(largest_cos(*sorted(sides))) < 1e-12
    second = abs(largest_cos(1, 1, 2)) < 1e-12   # 1, 1, 2 does not even make a triangle
    return ', '.join(k for k, t in (('i', first), ('ii', second)) if t) or 'ไม่มี'
