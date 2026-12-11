"""ข้อ 27 — A is the ellipse with foci 1, 5 and 2a = 6: (x − 3)²/9 + y²/5 = 1. B is the hyperbola with foci 1, 7 and
2a = 4: (x − 4)²/4 − y²/5 = 1. Equating y² gives 13x² − 96x + 108 = 0, x = 6 or 18/13. x = 6 is the shared vertex
(6, 0), one point; x = 18/13 gives y² > 0, two points. Three in all.

Ellipse foci f1, f2 with sum s; hyperbola foci g1, g2 with difference d (all on the real axis). ``check`` walks round
the ellipse and counts where ||P − g1| − |P − g2|| − d changes sign, plus touching points."""
import math

PARAMS = {'f1': 1, 'f2': 5, 's': 6, 'g1': 1, 'g2': 7, 'd': 4}
ANSWER = 3
VARIANTS = [{'g1': 0, 'g2': 6}, {'f1': -2, 'f2': 2, 'g1': -2, 'g2': 2, 'd': 2}, {'f1': 0, 'f2': 4, 'g1': 10, 'g2': 14,
                                                                                    'd': 2}]


def solve(f1=1, f2=5, s=6, g1=1, g2=7, d=4):
    ce, ae, cce = (f1 + f2) / 2, s / 2, abs(f2 - f1) / 2
    ch, ah, cch = (g1 + g2) / 2, d / 2, abs(g2 - g1) / 2
    be2, bh2 = ae * ae - cce * cce, cch * cch - ah * ah
    # be2·(1 − (x − ce)²/ae²) = bh2·((x − ch)²/ah² − 1)  →  A x² + B x + C = 0
    A = -be2 / ae ** 2 - bh2 / ah ** 2
    B = 2 * be2 * ce / ae ** 2 + 2 * bh2 * ch / ah ** 2
    C = be2 - be2 * ce * ce / ae ** 2 - bh2 * ch * ch / ah ** 2 + bh2
    disc = B * B - 4 * A * C
    if disc < -1e-12:
        return 0
    xs = {(-B + t * math.sqrt(max(disc, 0))) / (2 * A) for t in (1, -1)}
    count = 0
    for x in xs:
        y2 = be2 * (1 - (x - ce) ** 2 / ae ** 2)
        if y2 > 1e-9:
            count += 2
        elif y2 > -1e-9:
            count += 1
    return count


def check(f1=1, f2=5, s=6, g1=1, g2=7, d=4):
    ce, ae, cce = (f1 + f2) / 2, s / 2, abs(f2 - f1) / 2
    be = math.sqrt(ae * ae - cce * cce)
    N = 400000
    pts = [(ce + ae * math.cos(2 * math.pi * k / N), be * math.sin(2 * math.pi * k / N)) for k in range(N)]
    H = [abs(math.dist(p, (g1, 0)) - math.dist(p, (g2, 0))) - d for p in pts]
    count = 0
    for i in range(N):
        a, b, c = H[i - 1], H[i], H[(i + 1) % N]
        if b == 0 or a * b < 0:
            count += 1
        elif abs(b) < 1e-6 and abs(b) <= abs(a) and abs(b) <= abs(c) and a * c > 0:
            count += 1                                            # touching point
    return count
