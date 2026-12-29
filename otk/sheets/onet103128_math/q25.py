"""ข้อ 25 — x = 0 gives b = 4, no x² term gives b = 2a, so a = 2, c = 2, d = a − 2b = −6 and the sum is 2.

``check`` solves for a, c and d from values at x = 1, −1 and 2."""
PARAMS = {'constant': 4}
ANSWER = 2
VARIANTS = [{'constant': 6}, {'constant': -10}]


def solve(constant=4):
    b = constant
    a = b / 2
    return a + b + a + (a - 2 * b)


def check(constant=4):
    # x = 1: c + d + 4 = 0; x = −1: 4(b − a) = −c − d + 4; x = 2: 2a + b = 8c + 2d + 4
    b = constant
    c_plus_d = -constant
    a = b - (constant - c_plus_d) / 4
    c = (2 * a + b - constant - 2 * c_plus_d) / 6
    d = c_plus_d - c
    assert all(abs((x - 1) ** 2 * (a * x + b) - (c * x ** 3 + d * x + constant)) < 1e-9 for x in range(-5, 6))
    return a + b + c + d
