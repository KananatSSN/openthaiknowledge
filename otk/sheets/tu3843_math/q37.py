"""ข้อ 37 — with B at the origin, A = (0, 4), I = (3, 0): l₂ from E(0, 6) meets l₃ (y = −2) 10 along, so x = 10 − 8 = 2 and y = 6 − 5 = 1;
l₁ from F(0, 8) meets l₄ (y = −4) 15 along, so z = 15 − 11 = 4 and w = 9 − 6 = 3: w + x + y + z = 10.

The answer is the sum. Lengths follow the transcript (EH = 8 and CJ = 5 are marked uncertain there). ``check`` intersects the lines in
coordinates."""

from fractions import Fraction

PARAMS = {'ab': 4, 'bi': 3, 'eh': 8, 'cj': 5, 'fg': 11, 'dk': 6}
ANSWER = 10
VARIANTS = [{'eh': 7}, {'fg': 12}, {'cj': 4, 'dk': 5}]
TOL = 1e-6
NOTE = 'AB = 2AE = 2BC = 2EF = 2CD as printed; the figure is read as the transcript describes it.'


def solve(ab=4, bi=3, eh=8, cj=5, fg=11, dk=6):
    half = Fraction(ab, 2)
    hyp = Fraction((ab * ab + bi * bi) ** 0.5).limit_denominator(10 ** 6)
    # a point k above A on the vertical line, lines through it parallel to AI meet a horizontal at depth m below B
    def meet(k, m):
        drop = ab + k + m                       # vertical drop from the start point to the horizontal line
        along = drop * hyp / ab
        across = drop * Fraction(bi, ab)
        return along, across
    s2, h2 = meet(half, half)                   # E (one half above A) to l3 (one half below B)
    s1, h1 = meet(2 * half, 2 * half)           # F to l4
    v = (s2 - eh) + (h2 - cj) + (s1 - fg) + (h1 - dk)
    return int(v) if v.denominator == 1 else float(v)


def check(ab=4, bi=3, eh=8, cj=5, fg=11, dk=6):
    import math
    A, Ip = (0.0, float(ab)), (float(bi), 0.0)
    d = ((Ip[0] - A[0]) / math.dist(A, Ip), (Ip[1] - A[1]) / math.dist(A, Ip))
    E, Fp = (0.0, ab * 1.5), (0.0, ab * 2.0)
    C, D = (0.0, -ab / 2), (0.0, -float(ab))
    def hit(P, yline):
        t = (yline - P[1]) / d[1]
        return t, P[0] + t * d[0]
    t2, x2 = hit(E, C[1])
    t1, x1 = hit(Fp, D[1])
    v = (t2 - eh) + (x2 - cj) + (t1 - fg) + (x1 - dk)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
