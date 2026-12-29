"""ข้อ 7 — y = −3^(3/5), so y⁷ = −3^(21/5).

``check`` finds y by halving an interval."""

PARAMS = {'power': 5, 'value': -27, 'want': 7}
ANSWER = -3 ** (21 / 5)
VARIANTS = [{'value': -8}, {'want': 6}, {'power': 3, 'value': -10, 'want': 5}]


def solve(power=5, value=-27, want=7):
    size = abs(value) ** (want / power)
    return size if want % 2 == 0 else -size


def check(power=5, value=-27, want=7):
    lo, hi = float(value), 0.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** power < value else (lo, mid)
    y = 1.0
    for _ in range(want):
        y *= lo
    return y
