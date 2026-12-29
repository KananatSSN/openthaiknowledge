"""ข้อ 15 — f = 2x^(−1/2) − 2x + 3 − x⁻², f′(1) = −1 − 2 + 2 = −1, and the normal is y = x + 1.

``check`` takes a difference and tests the options."""
PARAMS = {'c': 2}                               # c·x³
ANSWER = '4'
VARIANTS = [{'c': 4}]
_O = ((1, -1, 3), (-1, 1, -1), (-5, 1 / 5, 9 / 5), (-1, 1, 1))


def solve(c=2):
    m, y = 1 - c, 4 - c
    return ', '.join(str(i) for i, (s, n, b) in enumerate(_O, 1) if s == m and n == -1 / m and b == y - n) or '5'


def check(c=2):
    def f(x):
        return (2 * x ** 1.5 - c * x ** 3 + 3 * x * x - 1) / x ** 2
    e = 1e-5
    m = (f(1 + e) - f(1 - e)) / (2 * e)
    return ', '.join(str(i) for i, (s, n, b) in enumerate(_O, 1) if abs(s - m) < 1e-6 and abs(n * m + 1) < 1e-6 and abs(n + b - f(1)) < 1e-9) or '5'
