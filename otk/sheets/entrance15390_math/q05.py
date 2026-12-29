"""ข้อ 5 — 5a = 15 gives a = 3; g⁻¹(−2) = −7/b and 3^(1 − 14/b) = 27 give b = −7.

``check`` tries whole a and b."""
PARAMS = {'v': 27, 'w': 15}
ANSWER = 37
VARIANTS = [{'v': 8, 'w': 10}, {'v': 64, 'w': 20}]


def solve(v=27, w=15):
    a = w / 5
    # each value here is a cube, so −14/b = 2
    assert a ** 3 == v
    return 3 / a - 4 * (2 * -7 + 5)


def check(v=27, w=15):
    for a in range(2, 12):
        for b in (b for b in range(-30, 31) if b):
            x = (-2 - 5) / b
            if abs(a ** (2 * x + 1) - v) < 1e-9 and a * 5 == w:
                return 3 * a ** -1 - 4 * (b * 2 + 5)
