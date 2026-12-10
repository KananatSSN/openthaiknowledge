"""ข้อ 1.22 — the rhombus has side 10 and height 8 (80) and the parallelogram base 10, height 6 (60): 400 − 140 = 260.

The answer is the shaded area. The figure is read as the transcript describes it. ``check`` uses the shoelace formula."""

PARAMS = {'s': 20, 'top': 6, 'bot': 6, 'side': 10}
ANSWER = 260
VARIANTS = [{'top': 4}, {'bot': 8}, {'s': 24}]
NOTE = 'The rhombus spans from 6 below AB to 6 above DC, so its height is 8.'


def solve(s=20, top=6, bot=6, side=10):
    rh_h = s - top - bot
    return s * s - side * rh_h - side * bot


def check(s=20, top=6, bot=6, side=10):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    yE = s - top
    yH = bot
    rh = shoe([(2, yE), (2 + side, yE), (side, yH), (0, yH)])
    pa = shoe([(0, yH), (side, yH), (side + bot, 0), (bot, 0)])
    return int(round(s * s - rh - pa))
