"""ข้อ 20 — AB = AC, AP = AQ, and both angles are 60° − ∠PAC. The answer is the option number.

``check`` measures with coordinates; w is 1 if A, B, C and the turn go the same way round."""
from cmath import rect
from math import pi

PARAMS = {'w': 1}
ANSWER = 3
VARIANTS = [{'w': -1}]


def solve(w=1):
    return 3 if w == 1 else None


def check(w=1):
    A, B = 0j, 1 + 0j
    turn = rect(1, pi / 3)
    C = B * (turn if w == 1 else turn.conjugate())
    out = set()
    for u, v in ((0.2, 0.3), (0.5, 0.1), (0.3, 0.6)):
        P = u * B + v * C
        R = P * turn

        def sides(*p):
            return sorted(round(abs(p[i] - p[i - 1]), 9) for i in range(3))
        s = sides(A, B, P)
        out.add(tuple(sides(*t) == s for t in ((A, B, R), (A, C, R), (B, C, R))))
    return {(False, True, False): 3}.get(out.pop()) if len(out) == 1 else None

