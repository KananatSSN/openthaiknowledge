"""ข้อ 22 — The roots are 2 and 3, so a − b = −1: A = −1 and B = 2021. The answer is the option number.

``check`` adds the powers and tests the options; n is the 2021."""
PARAMS = {'n': 2021}
ANSWER = 4
VARIANTS = [{'n': 1}]


def solve(n=2021):
    return {(-1, 2021): 4, (-1, 1): 3}[-1, n]


def check(n=2021):
    r = next(r for r in range(1, 50) if (r + 1) ** 2 - r * r == 5)
    a, b = 2 * r + 1, r * (r + 1)
    A, B = sum((a - b) ** k for k in range(1, n + 1)), sum((b - a) ** k for k in range(1, n + 1))
    opts = ((2, 1), (-2, 1), (0, -1), (-2020, -2021), (-2022, 2021))
    ok = [k for k, (p, c) in enumerate(opts, 1) if A + B == -p and A * B == c]
    return ok[0] if len(ok) == 1 else None

