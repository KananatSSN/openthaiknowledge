"""ข้อ 25 — x³ + y³ = 42 and x³ − y³ = 12, so x³ = 27 and x = 3.

``check`` finds y for the x and puts both into the equations; p and q are the 42 and the 12."""
PARAMS = {'p': 42, 'q': 12}
ANSWER = 3
VARIANTS = [{'p': 70, 'q': 58}]


def solve(p=42, q=12):
    return next(x for x in range(1, 50) if 2 * x ** 3 == p + q)


def check(p=42, q=12):
    for x in range(1, 50):
        lo, hi = 0.0, float(x)
        for _ in range(100):                                # the first equation in y between 0 and x
            y = (lo + hi) / 2
            lo, hi = (y, hi) if (x * x - x * y + y * y) * (x + y) < p else (lo, y)
        if abs((x * x - x * y + y * y) * (x + y) - p) < 1e-6 and abs((x * x + x * y + y * y) * (x - y) - q) < 1e-6:
            return x

