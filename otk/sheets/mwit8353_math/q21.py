"""ข้อ 21 — width 54; six equal cells w × h (3 columns, 2 rows), A₂ = 3w × (4h/3) below them, A₃ = 1.5w × 10h/3 on the right: 4.5w = 54
gives w = 12, and the drawn lines total 108 + 14h + 6w = 390 gives h = 15, so A₁ = 180 and ½A₁ = 90.

The answer is ½A₁. ``solve`` uses those relations; ``check`` lists every drawn segment for given w, h and searches w, h on a grid.
"""

PARAMS = {"W": 54, "L": 390, "k2": 4, "k3": 5}
ANSWER = 90.0
VARIANTS = [{"L": 320}, {"W": 45, "L": 290}, {"W": 52, "k2": 3, "k3": 4, "L": 332}]
TOL = 1e-9


def _shape(w, h, W, k2, k3):
    h2 = k2 * h / 3                               # A₂ = 3w·h2 = k2·w·h
    H = 2 * h + h2
    w3 = W - 3 * w
    return h2, H, w3


def solve(W=54, L=390, k2=4, k3=5):
    # w3·H = k3·w·h with H = h(2 + k2/3) gives w3 = k3·w/(2 + k2/3); 3w + w3 = W
    r = k3 / (2 + k2 / 3)
    w = W / (3 + r)
    # lines: 2W + 3H + 3w + 3w + 2·(2h) = L
    h = (L - 2 * W - 6 * w) / (3 * (2 + k2 / 3) + 4)
    return w * h / 2


def check(W=54, L=390, k2=4, k3=5):
    for wi in range(1, 4 * W):
        w = wi / 4
        for hi in range(1, 4 * L):
            h = hi / 4
            h2, H, w3 = _shape(w, h, W, k2, k3)
            if w3 <= 0 or abs(w3 * H - k3 * w * h) > 1e-9:
                continue
            segs = [W, W, H, H, H, 3 * w, 3 * w, 2 * h, 2 * h]
            if abs(sum(segs) - L) < 1e-9:
                return w * h / 2
    return None
