"""ข้อ 28 — The denominator is 4 on [−3, 1]; the numerator is 2 − 2x up to −1 and then 4: the area is 3 + 2 = 5.

``check`` adds trapezoids; p is the 3 in |x − 3|."""
PARAMS = {'p': 3}
ANSWER = 5
VARIANTS = [{'p': 5}]


def solve(p=3):
    # ∫(p − x) = 4p + 4 and ∫|x + 1| = 4 over [−3, 1]
    return (4 * p + 4 + 4) / 4


def check(p=3):
    def f(x):
        return (abs(x - p) + abs(x + 1)) / (abs(x + 3) + abs(x - 1))
    n = 400
    return round(sum((f(-3 + 4 * k / n) + f(-3 + 4 * (k + 1) / n)) / 2 * 4 / n for k in range(n)), 9)
