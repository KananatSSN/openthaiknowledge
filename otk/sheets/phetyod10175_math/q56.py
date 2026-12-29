"""ข้อ 56 — y′ = x(x − 4)/(x − 2)² > 0 and y″ = 8/(x − 2)³ > 0 hold together for x > 4.

``check`` tests both signs numerically on a grid."""
PARAMS = {'c': 2}
ANSWER = '(4, ∞)'
VARIANTS = [{'c': 3}]


def solve(c=2):
    return f'({2 * c}, ∞)'


def check(c=2):
    def y(x):
        return x * x / (x - c)
    good, h = [], 1e-4
    for k in range(-300, 301):
        x = k / 10 + 0.05
        if y(x + h) - y(x - h) > 0 and y(x + h) - 2 * y(x) + y(x - h) > 0:
            good.append(k)
    assert good == list(range(good[0], 301))
    return f'({good[0] / 10:g}, ∞)'
