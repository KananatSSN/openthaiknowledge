"""ข้อ 15 — a + b + c = −3, ab + bc + ca = −5 and abc = 8: the sum is −27 − 45 + 24 = −48.

``check`` finds the roots numerically; e is the 8."""
PARAMS = {'e': 8}
ANSWER = -48
VARIANTS = [{'e': 5}]


def solve(e=8):
    return (-3) ** 3 - 3 * -3 * -5 + 3 * e


def check(e=8):
    def f(x):
        return x ** 3 - 3 * x * x - 5 * x + e
    total, xs = 0.0, [-10.013 + k / 10 for k in range(200)]
    count = 0
    for a, b in zip(xs, xs[1:]):
        if f(a) * f(b) < 0:
            up = f(b) > 0
            for _ in range(100):
                x = (a + b) / 2
                a, b = (a, x) if (f(x) > 0) == up else (x, b)
            total += (-a) ** 3
            count += 1
    assert count == 3
    return round(total, 6)
