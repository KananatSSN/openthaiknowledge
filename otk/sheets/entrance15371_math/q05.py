"""ข้อ 5 — 25 · 5 · |z|⁶ = 1, so |z|² = 1/5.

``check`` halves for the size of z in the printed product."""
PARAMS = {'w': (3, 4)}
ANSWER = 0.2
VARIANTS = [{'w': (0, 1)}, {'w': (6, 8)}]


def solve(w=(3, 4)):
    return (25 * (w[0] ** 2 + w[1] ** 2) ** 0.5) ** (-1 / 3)


def check(w=(3, 4)):
    lo, hi = 0.0, 2.0
    for _ in range(200):
        r = (lo + hi) / 2
        z = r * complex(0.6, 0.8)
        lo, hi = (r, hi) if abs((7 - 24j) * complex(*w) * z ** 6) < 1 else (lo, r)
    z = lo * complex(0.6, 0.8)
    return (z * z.conjugate()).real
