"""f = (x² + p x)/(x² − 1) (p = −2): vertical asymptotes where x² = 1 and the numerator is non-zero, horizontal y = 1, no slant
asymptote; x-intercepts 0 and −p, y-intercept 0.

``features`` reads them off the formula; ``features_numeric`` finds poles and zeros on a grid by bisection and the
horizontal asymptote from far values.
"""


def features(p):
    poles = tuple(x for x in (-1.0, 1.0) if x * x + p * x != 0)
    zeros = tuple(sorted({0.0, -p} - set(x for x in (-1.0, 1.0))))
    return (poles, 1.0, None, zeros, 0.0)


def features_numeric(p):
    def f(x):
        d = x * x - 1
        return (x * x + p * x) / d if d else float("inf")

    grid = [-10 + i * 0.00731 for i in range(int(20 / 0.00731))]
    poles, zeros = [], []
    for a, b in zip(grid, grid[1:]):
        fa, fb = f(a), f(b)
        if fa * fb < 0:
            big = abs(fa) + abs(fb) > 50
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
            (poles if big else zeros).append(round((a + b) / 2, 6))
    slope = (f(2e7) - f(1e7)) / 1e7
    return (tuple(poles), round(f(1e8), 6), None if abs(slope) < 1e-9 else slope, tuple(zeros), f(0.0))
