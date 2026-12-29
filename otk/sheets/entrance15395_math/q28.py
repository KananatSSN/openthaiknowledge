"""ข้อ 28 — 7a + b = 5 and 6a + b = 4: a = 1, b = −2.

``check`` tests the options in the two conditions."""
PARAMS = {'avg': 5}
ANSWER = '4'
VARIANTS = [{'avg': 6.5}]
_O = ((7 / 12, 11 / 12), (-2 / 3, 8), (5 / 2, -11), (1, -2))


def solve(avg=5):
    a = avg - 4
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o[0] - a) + abs(o[1] - 4 + 6 * a) < 1e-9)


def check(avg=5):
    def f(a, b, t):
        return a * t * t + b * t + 4
    h = 0.5                                     # a central difference is exact for a quadratic
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if abs((f(a, b, 5) - f(a, b, 2)) / 3 - avg) < 1e-9
                     and abs((f(a, b, 3 + h) - f(a, b, 3 - h)) / (2 * h) - 4) < 1e-9)
