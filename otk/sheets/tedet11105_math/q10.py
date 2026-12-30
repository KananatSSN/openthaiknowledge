"""ข้อ 10 — The dog weighs 4,900 g.

``check`` tries the weight; s is the sum in grams."""
PARAMS = {'s': 7400}
ANSWER = 896
VARIANTS = [{'s': 8200}]


def solve(s=7400):
    a, b = divmod((s + 2400) // 2, 1000)
    return b - a


def check(s=7400):
    return next(b - a for a in range(20) for b in range(1000) if 2 * (1000 * a + b) - 2400 == s)

