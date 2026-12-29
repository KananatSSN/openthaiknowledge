"""ข้อ 7 — Q₃ = 30 and (30 − Q₁)/(30 + Q₁) = 0.2.

``check`` tries tenths for Q₁."""
PARAMS = {'q3': 30, 'coef': 0.2}
ANSWER = 20
VARIANTS = [{'q3': 45}, {'coef': 0.5}]


def solve(q3=30, coef=0.2):
    return round(q3 * (1 - coef) / (1 + coef), 9)


def check(q3=30, coef=0.2):
    return next(k / 10 for k in range(0, 10 * q3) if abs((q3 - k / 10) / (q3 + k / 10) - coef) < 1e-9)
