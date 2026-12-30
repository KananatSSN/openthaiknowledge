"""ข้อ 11 — x² = 2 ± √3, so the positive roots are about 0.52 and 1.93: two roots in [0, 3].

``check`` counts sign changes; b is the coefficient 4."""
PARAMS = {'b': 4}
ANSWER = 2
VARIANTS = [{'b': 10}]


def solve(b=4):
    r = (b * b - 4) ** 0.5
    return sum(0 <= u <= 9 for u in ((b - r) / 2, (b + r) / 2))


def check(b=4):
    v = [(k / 100) ** 4 - b * (k / 100) ** 2 + 1 for k in range(0, 301)]
    return sum(a == 0 for a in v) + sum(p * q < 0 for p, q in zip(v, v[1:]))
