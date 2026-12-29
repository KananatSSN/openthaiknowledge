"""ข้อ 35 — the mean is 13 and s = 6: 13 + 9.

``check`` tries whole ages."""
PARAMS = {'total': 117, 'var': 36, 'z': 1.5}
ANSWER = 22
VARIANTS = [{'z': 0.5}, {'var': 16}]


def solve(total=117, var=36, z=1.5):
    return total / 9 + z * var ** 0.5


def check(total=117, var=36, z=1.5):
    return next(x for x in range(1, 120) if x > total / 9 and abs((x - total / 9) ** 2 - z * z * var) < 1e-9)
