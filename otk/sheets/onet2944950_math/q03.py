"""ข้อ 3 — x² + 2 = x + a² with x = 1 − a gives 3 − 2a = 1 − a, so a = 2.

``check`` tries quarters; s is the 1 in x + a = 1."""
PARAMS = {'s': 1}
ANSWER = 2
VARIANTS = [{'s': 0}]


def solve(s=1):
    # (s − a)² + 2 = (s − a) + a²: s² − 2as + 2 = s − a
    return (s * s - s + 2) / (2 * s - 1)


def check(s=1):
    return next(k / 4 for k in range(-80, 81) if (s - k / 4 - 1) ** 2 + 2 * (s - k / 4) + 1 == s - k / 4 + (k / 4) ** 2)

