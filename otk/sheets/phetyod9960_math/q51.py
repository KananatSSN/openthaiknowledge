"""ข้อ 51 — 3p − q = 14(x² − 2x + 5) and p = (x² + 2x + 5)(x² − 2x + 5), so f = x² − 2x + 5 and f′(5) = 8.

``check`` tests every integer pair b, c by division."""
PARAMS = {'x': 5}
ANSWER = 8
VARIANTS = [{'x': 4}]


def solve(x=5):
    p, q = (1, 0, 6, 0, 25), (3, 0, 4, 28, 5)
    r = [3 * a - b for a, b in zip(p, q)][2:]
    return 2 * x + r[1] / r[0]


def check(x=5):
    def divides(b, c, poly):
        work = list(poly)
        for i in range(3):
            work[i + 1] -= b * work[i]
            work[i + 2] -= c * work[i]
        return work[3] == work[4] == 0
    hits = [(b, c) for b in range(-30, 31) for c in range(-30, 31)
            if divides(b, c, (1, 0, 6, 0, 25)) and divides(b, c, (3, 0, 4, 28, 5))]
    assert len(hits) == 1
    return 2 * x + hits[0][0]
