"""ข้อ 23 — With z₄ = 24 the y are −2, 4, 16, 34, 58 and x₆ = −2 + 110 = 108 (z₄ is not given; the pattern 6, 12, 18 is continued).

``check`` builds the three rows step by step; step is the 6 of the third row."""
PARAMS = {'step': 6}
ANSWER = 108
VARIANTS = [{'step': 4}]


def solve(step=6):
    # x₆ = x₁ + 5y₁ + 4z₁ + 3z₂ + 2z₃ + z₄
    return -2 + 5 * -2 + step * (4 * 1 + 3 * 2 + 2 * 3 + 4)


def check(step=6):
    x, y, z = -2, -2, step
    for _ in range(5):
        x, y, z = x + y, y + z, z + step
    return x

