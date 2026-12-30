"""ข้อ 17 — The first piece reaches (−∞, 5] and the second (a² + 1, ∞), so a² = 4: a = 2 among the options.

``check`` compares the ends of the ranges numerically; r is the 3 in 2x + 3."""
PARAMS = {'r': 3}
ANSWER = 2
VARIANTS = [{'r': 8}]


def solve(r=3):
    return next(a for a in (7, 5, 4, 3, 2) if a * a + 1 == r + 2)


def check(r=3):
    good = []
    for a in (7, 5, 4, 3, 2):
        # values just right of 1 must continue from f(1) without a gap or an overlap
        top, start = 2 * 1 + r, [a * a * (1 + 10.0 ** -k) + 1 for k in (6, 9)]
        if 0 < start[0] - top < 1e-3 and 0 < start[1] - top < 1e-6:
            good.append(a)
    assert len(good) == 1
    return good[0]
