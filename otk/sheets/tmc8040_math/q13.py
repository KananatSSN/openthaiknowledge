"""ข้อ 13 — αβ(α + β) = 11/9 · 12/9 = 132/81.

``check`` computes the complex roots; c is the 11."""
PARAMS = {'c': 11}
ANSWER = 132 / 81
VARIANTS = [{'c': 5}]


def solve(c=11):
    return c / 9 * 12 / 9


def check(c=11):
    d = (144 - 36 * c + 0j) ** 0.5
    a, b = (12 + d) / 18, (12 - d) / 18
    v = a * a * b + b * b * a
    assert abs(v.imag) < 1e-12
    return round(v.real, 12)
