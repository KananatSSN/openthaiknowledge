"""ข้อ 17 — Both weigh 50, so the third weighs 165 − 100 = 65, and the variance is (25 + 25 + 100)/3 = 50, as given.

``check`` looks for weights that fit both numbers."""
PARAMS = {'mean': 55, 'var': 50}
ANSWER = 65
VARIANTS = [{'mean': 52, 'var': 8}]


def solve(mean=55, var=50):
    return 3 * mean - 100


def check(mean=55, var=50):
    r = [w for w in range(20, 150) if (100 + w) == 3 * mean and 2 * (50 - mean) ** 2 + (w - mean) ** 2 == 3 * var]
    return r[0] if len(r) == 1 else None
