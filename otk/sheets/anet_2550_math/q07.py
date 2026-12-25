"""ข้อ 7 — k = 9, l = 4: (x − 4)²/16 + (y − 3)²/36 = 1. The axes are 12 and 8 and the foci 4√5 apart; (2, 6) gives ¼ + ¼, so it is not on it.

``major``, ``minor``, ``focal2`` (the distance of the foci squared) and ``P`` are the claims. The answer lists the wrong ones. ``check`` walks
round the ellipse."""
import math

PARAMS = {'major': 12, 'minor': 8, 'focal2': 80, 'P': (2, 6)}
ANSWER = (4,)
VARIANTS = [{'P': (4, 9)}, {'major': 6}, {'focal2': 20, 'P': (8, 3)}]


def solve(major, minor, focal2, P):
    on = 9 * (P[0] - 4) ** 2 + 4 * (P[1] - 3) ** 2 == 9 * 16
    return tuple(i for i, r in enumerate((major == 12, minor == 8, focal2 == 4 * (36 - 16), on), 1) if not r)


def check(major, minor, focal2, P):
    b = 4 * math.sqrt(9 / 4)                              # x runs 4 from the centre to the Y axis
    ring = [(4 + 4 * math.cos(math.radians(d)), 3 + b * math.sin(math.radians(d))) for d in range(360)]
    across = [math.dist(ring[d], ring[d + 180]) for d in range(180)]
    c = math.sqrt(focal2) / 2
    sums = [math.dist(p, (4, 3 + c)) + math.dist(p, (4, 3 - c)) for p in ring]
    s = math.dist(P, (4, 3 + math.sqrt(20))) + math.dist(P, (4, 3 - math.sqrt(20)))
    right = (abs(max(across) - major) < 1e-9, abs(min(across) - minor) < 1e-9, max(sums) - min(sums) < 1e-9, abs(s - max(across)) < 1e-9)
    return tuple(i for i, r in enumerate(right, 1) if not r)
