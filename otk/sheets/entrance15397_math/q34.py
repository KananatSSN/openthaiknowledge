"""ข้อ 34 — 1: f(x) = 2x^(3/2) + x − 3. 2: the derivative of x^(−1/2)/2 is −x^(−3/2)/4, so it is right too. (The key names 1 only.)

``check`` integrates, and takes differences."""
from math import sqrt

PARAMS = {'y1': 0}                              # f(1) in statement 1
ANSWER = '1, 2'
VARIANTS = [{'y1': 1}]


def solve(y1=0):
    return '1, 2' if y1 - 2 - 1 == -3 else '2'


def check(y1=0):
    def g(u):                                   # ∫(3√x + 1)dx with x = u²
        return (3 * u + 1) * 2 * u
    one = abs(y1 - (g(0) + 4 * g(0.5) + g(1)) / 6 + 3) < 1e-9
    h = 1e-5

    def d(f, x):
        return (f(x + h) - f(x - h)) / (2 * h)
    two = all(abs(d(lambda t: 1 / (2 * sqrt(t)) + 1, x) + 1 / (4 * x ** 1.5)) < 1e-6 for x in (0.5, 1, 4))
    three = all(abs((sqrt(a + k) - sqrt(a)) / k - 1 / (sqrt(a + k) - sqrt(a))) < 1e-9 for a in (1, 4) for k in (1, 5))
    four = all(d(lambda t: 1 - t * t, x) >= 0 for x in (0.5, 1, 2))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
