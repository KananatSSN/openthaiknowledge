"""ข้อ 3 — b = 3 and a + c + 2 = 2(b + 3) = 12.

``check`` finds a and c from their sum and product."""
PARAMS = {'prod': 27, 'up': 3}
ANSWER = 13
VARIANTS = [{'prod': 8}, {'up': 4}]


def solve(prod=27, up=3):
    b = round(prod ** (1 / 3))
    return 2 * (b + up) - 2 + b


def check(prod=27, up=3):
    b = next(b for b in range(1, 50) if b ** 3 == prod)
    s = 2 * (b + up) - 2
    r = (s * s - 4 * b * b) ** 0.5
    a, c = (s - r) / 2, (s + r) / 2
    assert abs((b + up - a) - (c + 2 - b - up)) < 1e-9 and abs(b / a - c / b) < 1e-9
    return a + b + c
