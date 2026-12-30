"""ข้อ 79 — The sum is 2(a² + b² + c²) + (ab + bc + ca) = 2 · 3 − 1 = 5.

``check`` finds the complex roots; p is the coefficient of x, −p."""
PARAMS = {'p': 1}
ANSWER = 5
VARIANTS = [{'p': 3}]


def solve(p=1):
    # a + b + c = 1 and ab + bc + ca = −p
    return 2 * (1 + 2 * p) - p


def check(p=1):
    r = [complex(0.4, 0.9) ** k for k in range(3)]
    for _ in range(300):
        for i in range(3):
            z, rest = r[i], 1
            for j in range(3):
                if j != i:
                    rest *= z - r[j]
            r[i] = z - (z ** 3 - z * z - p * z - 1) / rest
    a, b, c = r
    total = sum((x ** 3 - y ** 3) / (x - y) for x, y in ((a, b), (b, c), (c, a)))
    assert abs(total.imag) < 1e-9
    return round(total.real, 9)
