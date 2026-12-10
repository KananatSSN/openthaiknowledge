"""ข้อ 1.4 — with PD = 13 as the figure labels it: AD = 12, so a² = 169 − 144 = 25, b² = 25 + 9 = 34 and c² = 25 + 36 = 61: a² + b² − c² = −2.

The answer is a² + b² − c². The stem's PD = 15 gives 54, not a choice; the figure's 13 is used. ``check`` places the points."""

PARAMS = {'pd': 13, 'gaps': (3, 3, 6)}
ANSWER = -2
VARIANTS = [{'pd': 15}, {'gaps': (2, 3, 7)}, {'pd': 20, 'gaps': (4, 4, 4)}]
NOTE = 'The stem prints PD = 15 but the figure labels 13; only 13 gives a choice.'


def solve(pd=13, gaps=(3, 3, 6)):
    ad = sum(gaps)
    a2 = pd * pd - ad * ad
    b2 = a2 + gaps[0] ** 2
    c2 = a2 + (gaps[0] + gaps[1]) ** 2
    return a2 + b2 - c2


def check(pd=13, gaps=(3, 3, 6)):
    import math
    ad = sum(gaps)
    P = (0.0, math.sqrt(pd * pd - ad * ad))
    pts = [0, gaps[0], gaps[0] + gaps[1]]
    a, b, c = (math.dist(P, (x, 0.0)) for x in pts)
    v = a * a + b * b - c * c
    return int(round(v))
