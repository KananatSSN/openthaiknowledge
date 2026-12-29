"""ข้อ 19 — f = 2(x² − 4x + 5)(x + 1): f(1) = 8 and f(−1) = 0.

``check`` tries whole a and b with the complex root."""
PARAMS = {'c': 10}
ANSWER = '8, 0'                                 # f(1), f(−1)
VARIANTS = [{'c': -10}, {'c': 20}]


def solve(c=10):
    r = -c // 10                                # the real root
    return f'{4 * (1 - r)}, {20 * (-1 - r)}'


def check(c=10):
    z = 2 + 1j
    (a, b), = [(a, b) for a in range(-60, 61) for b in range(-60, 61) if 2 * z ** 3 + a * z ** 2 + b * z + c == 0]
    return f'{2 + a + b + c}, {-2 + a - b + c}'
