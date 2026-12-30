"""ข้อ 24 — p + q = 18 and (p − 8)² + (q − 8)² = 10 give 7 and 11: q − p = 4.

``check`` searches tenths; var is the variance."""
PARAMS = {'var': 5}
ANSWER = 4
VARIANTS = [{'var': 6.125}]


def solve(var=5):
    # with u + v = 2 and u² + v² = 4·var − 10: (v − u)² = 2(u² + v²) − 4
    return (2 * (4 * var - 10) - 4) ** 0.5


def check(var=5):
    for i in range(0, 90):
        p, q = i / 10, 18 - i / 10
        data = (5, p, q, 9)
        mean = sum(data) / 4
        if abs(mean - 8) < 1e-9 and abs(sum((x - mean) ** 2 for x in data) / 4 - var) < 1e-9:
            return round(q - p, 9)
    raise ValueError('no solution')
