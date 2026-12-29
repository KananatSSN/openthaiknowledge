"""ข้อ 49 — f′(0) = (2b + a)/b² = 4 and f″(0) = −2f′(0)/b = −8 give b = 1 and a = 2.

``check`` tries halves for a and b with quotients of f."""
PARAMS = {'d1': 4, 'd2': -8}
ANSWER = -2
VARIANTS = [{'d1': 3, 'd2': -6}, {'d1': 2, 'd2': -2}]


def solve(d1=4, d2=-8):
    b = -2 * d1 / d2
    return -(d1 * b * b - 2 * b) / b


def check(d1=4, d2=-8):
    h, out = 1e-3, set()
    for i in range(-20, 21):
        for j in range(-20, 21):
            a, b = i / 2, j / 2
            if a and b:
                p, q, r = ((2 * x - a) / (x + b) for x in (-h, 0, h))
                if abs((r - p) / (2 * h) - d1) < 1e-2 and abs((r - 2 * q + p) / h ** 2 - d2) < 1e-2:
                    out.add(q)
    v, = out
    return v
