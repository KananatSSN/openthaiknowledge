"""ข้อ 29 — Σxy = 3a + 18 − a + a + 4 = 31 gives a = 3; ȳ = 5, so y = 5 + 1.55 · 4.

``check`` finds a by trying thirds and the line by least squares."""
PARAMS = {'m': 1.55}
ANSWER = 11.2
VARIANTS = [{'m': 1.4}, {'m': 1.7}]


def solve(m=1.55):
    a = (20 * m - 22) / 3
    return (4 * a + 13) / 5 + 4 * m


def check(m=1.55):
    xs, best = (-3, -1, 0, 1, 3), None
    for k in range(-100, 101):
        a = k / 3
        ys = (0, a, a + 3, a + 4, a + 6)
        my = sum(ys) / 5
        s = sum(x * (y - my) for x, y in zip(xs, ys)) / sum(x * x for x in xs)
        if best is None or abs(s - m) < best[0]:
            best = abs(s - m), my + s * 4
    assert best[0] < 1e-9
    return best[1]
