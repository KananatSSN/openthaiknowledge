"""ข้อ 18 — a₅/a₂ = r³ = 64, so r = 4.

The answer is r. ``check`` tries whole ratios."""

PARAMS = {'a2': 3, 'a5': 192}
ANSWER = 4
VARIANTS = [{'a5': 24}, {'a5': -81}, {'a2': 5, 'a5': 625}]


def solve(a2=3, a5=192):
    v = round(abs(a5 / a2) ** (1 / 3))
    return v if a5 * a2 > 0 else -v


def check(a2=3, a5=192):
    return next(r for r in range(-20, 21) if r and a2 * r ** 3 == a5)
