"""ข้อ 22 — A is the far end of the diameter from O, (8, −6); the line there is 4x − 3y = 50.

``check`` finds A on the circle opposite O and tests the options."""
PARAMS = {'d': -8, 'e': 6}
ANSWER = '4, -3, 50'
VARIANTS = [{'d': -6, 'e': 8}, {'d': -10, 'e': 24}]


def solve(d=-8, e=6):
    k = next(k for k in range(50, 0, -1) if d % k == 0 and e % k == 0)
    return f'{-d // k}, {-e // k}, {(d * d + e * e) // k}'


def check(d=-8, e=6):
    pts = [(x, y) for x in range(-60, 61) for y in range(-60, 61) if x * x + y * y + d * x + e * y == 0]
    a = max(pts, key=lambda p: p[0] ** 2 + p[1] ** 2)
    p, q = a
    k = next(k for k in range(100, 0, -1) if p % k == 0 and q % k == 0)
    return f'{p // k}, {q // k}, {(p * p + q * q) // k}'
