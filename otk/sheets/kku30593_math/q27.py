"""ข้อ 27 — a₆/a₃ = r³ = 8, so r = 2.

The answer is r. ``check`` tries whole ratios."""

PARAMS = {'a3': 20, 'a6': 160}
ANSWER = 2
VARIANTS = [{'a6': 540}, {'a6': -2500}, {'a3': 3, 'a6': 192}]


def solve(a3=20, a6=160):
    v = round(abs(a6 / a3) ** (1 / 3))
    return v if a6 * a3 > 0 else -v


def check(a3=20, a6=160):
    return next(r for r in range(-20, 21) if r and a3 * r ** 3 == a6)
