"""ข้อ 11 — The denominator must be positive. x > 0: 2 − 3x > 5x, x < 1/4. x < −2: 2 − 3x > −5x − 10, x > −6.

``check`` tests sixteenths."""
PARAMS = {'k': 5}
ANSWER = '1'
VARIANTS = [{'k': 4}]


def solve(k=5):
    return '1' if (2 / (3 + k), -(2 + 2 * k) / (k - 3)) == (1 / 4, -6) else 'ไม่มี'


def check(k=5):
    G = [j / 16 for j in range(-320, 321)]
    A = [x for x in G if abs(x + 1) != 1 and abs(3 * x - 2) / (abs(x + 1) - 1) > k]
    opts = (lambda x: -6 < x < -2 or 0 < x < 1 / 4, lambda x: -6 < x < -2 or -1 < x < 1 / 4,
            lambda x: -6 < x < -1 or 0 < x < 1 / 4, lambda x: -6 < x < -1 or x > -1)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if A == [x for x in G if o(x)]) or 'ไม่มี'
