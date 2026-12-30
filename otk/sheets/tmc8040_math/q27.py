"""ข้อ 27 — BF = 40, EF = 30, and tan ∠ABE = 3/4; F is 40 sin 2θ = 40 · 24/25 = 38.4 cm from AB: 384 mm.

``check`` finds the reflected point with coordinates; e is AE."""
PARAMS = {'e': 30}
ANSWER = 384
VARIANTS = [{'e': 20}]


def solve(e=30):
    # sin 2θ = 2t/(1 + t²) with t = e/40
    return round(400 * 2 * (e / 40) / (1 + (e / 40) ** 2), 6)


def check(e=30):
    # B = (0, 0), A = (0, 40), E = (e, 40): reflect A in BE
    k = 2 * (0 * e + 40 * 40) / (e * e + 1600)
    x, y = k * e, k * 40 - 40
    assert 0 < y < 40 and abs((x - e) ** 2 + (y - 40) ** 2 - e * e) < 1e-6
    return round(10 * x, 6)
