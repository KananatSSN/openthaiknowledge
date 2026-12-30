"""ข้อ 14 — (x² − 3x)² = 9: x² − 3x = 3 has two real roots with the sum 3 and x² − 3x = −3 has none.

``check`` finds the roots by bisection; c is the 9."""
PARAMS = {'c': 9}
ANSWER = 3
VARIANTS = [{'c': 4}]


def solve(c=9):
    return 3 if c > 81 / 16 else 6


def check(c=9):
    def f(x):
        return x ** 4 - 6 * x ** 3 + 9 * x * x - c
    total, xs = 0.0, [k / 32 + 0.001 for k in range(-160, 257)]
    for a, b in zip(xs, xs[1:]):
        if f(a) * f(b) < 0:
            up = f(b) > 0
            for _ in range(80):
                x = (a + b) / 2
                a, b = (a, x) if (f(x) > 0) == up else (x, b)
            total += a
    return round(total, 9)
