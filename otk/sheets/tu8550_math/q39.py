"""ข้อ 39 — tangency at x₀ = a + b needs 2x₀ − a = −1 and f(x₀) = −x₀ + 5; eliminating b gives a² − 8a + 15 = 0, a = 3 or 5: the sum
is 8.

The answer is the sum of a. ``check`` scans a and tests tangency numerically."""

PARAMS = {'m': -1, 'c': 5}
ANSWER = 8
VARIANTS = [{'c': -1}, {'m': 1, 'c': -1}, {'m': -3, 'c': 5}]
TOL = 1e-6
NOTE = 'The line is y = mx + c; variants keep two real values of a with whole thousandths.'


def solve(m=-1, c=5):
    # b = (m - a)/2 from a + 2b = m; x0 = (a + m)/2; f(x0) = m x0 + c
    # x0^2 - a x0 - 3b - m x0 - c = 0  ->  quadratic in a
    def g(a):
        b = (m - a) / 2
        x0 = a + b
        return x0 * x0 - a * x0 - 3 * b - m * x0 - c
    # g is quadratic in a: fit through three points
    y0, y1, y2 = g(0.0), g(1.0), g(2.0)
    A2 = (y2 - 2 * y1 + y0) / 2
    B2 = y1 - y0 - A2
    return -B2 / A2


def check(m=-1, c=5):
    sols = []
    for i in range(-400000, 400001):
        a = i / 1000
        b = (m - a) / 2
        x0 = a + b
        if abs(2 * x0 - a - m) < 1e-12 and abs(x0 * x0 - a * x0 - 3 * b - (m * x0 + c)) < 1e-9:
            sols.append(a)
    return sum(sols)
