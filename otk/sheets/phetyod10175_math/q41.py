"""ข้อ 41 — t = x/y satisfies 2004t³ − 6012t² + 6015t − 2005 = 0; Π(1 − t) = 2/2004, so A = 1002.

``check`` finds the three ratios numerically and tests them in the system."""
PARAMS = {'p': 2005}
ANSWER = 1002
VARIANTS = [{'p': 2006}]


def solve(p=2005):
    q = 2004
    return q / (q - 3 * q + 3 * p - p)


def check(p=2005):
    q = 2004
    t = [1 + complex(0.4, 0.9) ** k / 5 for k in range(3)]
    for _ in range(500):
        for i in range(3):
            f, g = t[i] ** 3 - 3 * t[i] ** 2 + 3 * p / q * t[i] - p / q, 1
            for j in range(3):
                if j != i:
                    g *= t[i] - t[j]
            t[i] -= f / g
    product = 1
    for r in t:
        y = (q / (1 - 3 * r)) ** (1 / 3)
        x = r * y
        assert abs(x ** 3 - 3 * x * x * y - p) < 1e-3 and abs(y ** 3 - 3 * x * y * y - q) < 1e-3
        product *= 1 - r
    return (1 / product).real
