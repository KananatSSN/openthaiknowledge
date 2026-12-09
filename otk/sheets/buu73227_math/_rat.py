"""y = (x² + c)/(x² − k²) (c = 4, k = 1): y-intercept −c/k², vertical asymptotes x = ±k (the numerator does not vanish there),
horizontal asymptote y = 1 (equal degrees), no slant asymptote.

``features`` reads them off the formula; ``features_numeric`` finds the poles by watching |y| blow up on a grid, and the
horizontal asymptote and slant slope from far values.
"""


def features(c, k):
    return (-c / (k * k), (-k, k), 1.0, None)


def features_numeric(c, k):
    def y(x):
        d = x * x - k * k
        return (x * x + c) / d if d else float("inf")

    poles = []
    grid = [-10 + i * 0.00731 for i in range(int(20 / 0.00731))]
    for a, b in zip(grid, grid[1:]):
        if y(a) * y(b) < 0 and abs(y(a)) + abs(y(b)) > 50:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if y(a) * y(m) > 0 else (a, m)
            poles.append(round((a + b) / 2, 6))
    far = y(1e7)
    slope = (y(2e7) - y(1e7)) / 1e7
    return (y(0.0), tuple(poles), round(far, 6), None if abs(slope) < 1e-9 else slope)
