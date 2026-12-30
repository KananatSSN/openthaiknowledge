"""ข้อ 26 — y = kx gives (k − 1)(k² + 4k + 1) = 0, so the slopes are −2 − √3, −2 + √3, 1 and |t + mc| = |−4| = 4.

``check`` finds the slopes by bisection; p is the 3 of both mixed terms."""
PARAMS = {'p': 3}
ANSWER = 4
VARIANTS = [{'p': 5}]


def solve(p=3):
    # (k − 1)(k² + (p + 1)k + 1) = 0 and c = 1
    return p + 1


def check(p=3):
    def g(k):
        return k ** 3 + p * k * k - p * k - 1
    found, xs = [], [j / 50 + 0.0007 for j in range(-500, 501)]
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            up = g(b) > 0
            for _ in range(80):
                x = (a + b) / 2
                a, b = (a, x) if (g(x) > 0) == up else (x, b)
            found.append(a)
    t, m, c = found
    return round(abs(t + m * c), 9)
