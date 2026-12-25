"""ข้อ 29 — C₁₂ = −(−3 − x) = 4 gives x = 1, det A = 2 and det(2A) = 8·2 = 16.

``c`` is the 4. ``check`` expands along another row for whole x."""
PARAMS = {'c': 4}
ANSWER = 16
VARIANTS = [{'c': 3}, {'c': 5}, {'c': 0}]


def solve(c):
    x = c - 3
    # det A = x·(−1) − (−3 − x) + (−x)
    return 8 * (3 - x)


def check(c):
    for x in range(-20, 21):
        A = [[2 * v for v in r] for r in ((x, 1, 1), (3, 1, 1), (x, 0, -1))]
        if -(3 * -1 - 1 * x) == c:
            (a, b, d), (e, f, g), (h, i, j) = A
            return h * (b * g - d * f) - i * (a * g - d * e) + j * (a * f - b * e)
    return None
