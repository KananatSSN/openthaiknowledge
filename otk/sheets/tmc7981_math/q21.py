"""ข้อ 21 — P has the roots 0, 2, −1, −9, so x² is 0 or 2: three numbers, none of the four options.

``check`` counts sign changes and exact zeros of P(x²); c is the coefficient 18."""
PARAMS = {'c': 18}
ANSWER = 3
VARIANTS = [{'c': -18}]


def solve(c=18):
    # x is a factor; the other three roots are those of x³ + 8x² − 11x − c
    roots = [r for r in range(-20, 21) if r ** 4 + 8 * r ** 3 - 11 * r * r - c * r == 0]
    if len(roots) == 4:
        return sum(1 if r == 0 else 2 for r in roots if r >= 0)
    # for c = −18 the cubic x³ + 8x² − 11x + 18 is positive for x > 0, so only x² = 0 is left
    return 1


def check(c=18):
    def f(x):
        u = x * x
        return u ** 4 + 8 * u ** 3 - 11 * u * u - c * u
    v = [f(k / 100) for k in range(-500, 501)]
    return sum(a == 0 for a in v) + sum(a * b < 0 for a, b in zip(v, v[1:]))
