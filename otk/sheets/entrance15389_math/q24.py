"""ข้อ 24 — h = 5 − (x + 2)², so h(1) = −4 = 3g(1) − 10.

``check`` passes a quadratic through (−4, 1), (−2, 5) and (0, 1)."""
PARAMS = {'h0': 1}
ANSWER = 2
VARIANTS = [{'h0': -3}, {'h0': 4}]


def solve(h0=1):
    return (9 * (h0 - 5) / 4 + 5 + 10) / 3


def check(h0=1):
    pts = ((-4, h0), (-2, 5), (0, h0))          # equally high on both sides of −2
    h1 = 0
    for i, (a, v) in enumerate(pts):
        w = v
        for j, (b, _) in enumerate(pts):
            if i != j:
                w *= (1 - b) / (a - b)
        h1 += w
    return (h1 + 10) / 3
