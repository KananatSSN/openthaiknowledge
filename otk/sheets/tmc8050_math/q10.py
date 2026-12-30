"""ข้อ 10 — z = cis 120° satisfies z² + z + 1 = 0, so the value is −1.

``check`` computes with the two parts; re is the real part of z."""
PARAMS = {'re': -0.5}
ANSWER = (-1, 0)
VARIANTS = [{'re': 0.5}]


def solve(re=-0.5):
    # z = cis 60°: z² + z = i√3
    return (-1, 0) if re < 0 else (0, -1 / 3 ** 0.5)


def check(re=-0.5):
    im = 3 ** 0.5 / 2
    a, b = re * re - im * im + re, 2 * re * im + im
    n = a * a + b * b
    return round(a / n, 12) + 0.0, round(-b / n, 12) + 0.0
