"""ข้อ 15 — (x − 2k + 1)² = 4k(y − 2k) has slope (3 − 2k)/(2k) at x = 2; it equals 4k: 8k² + 2k − 3 = 0.

``check`` takes the curve from the distances, its slope by a difference, and bisects for k."""
PARAMS = {'m': 4}                               # the line x + mky = 0
ANSWER = -0.25
VARIANTS = [{'m': 2}]


def solve(m=4):
    return -1 / m


def check(m=4):
    def y(x, k):                                # (x − 2k + 1)² + (y − 3k)² = (y − k)²
        return ((x - 2 * k + 1) ** 2 + 8 * k * k) / (4 * k)

    def g(k):
        return k * ((y(2.5, k) - y(1.5, k)) - m * k)
    s = 0
    for j in range(-300, 300):
        a, b = (j + 0.37) / 60, (j + 1.37) / 60
        if g(a) * g(b) < 0:
            for _ in range(80):
                c = (a + b) / 2
                a, b = (a, c) if g(a) * g(c) <= 0 else (c, b)
            s += a
    return s
