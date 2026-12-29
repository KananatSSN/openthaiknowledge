"""ข้อ 97 — ∠ODA = 90 − 53 = 37° = ∠OAD, so ∠DOC = 74° and x = 16°.

``check`` places the circle and the tangent."""
import math

PARAMS = {'t': 53}
ANSWER = 16
VARIANTS = [{'t': 60}, {'t': 50}, {'t': 72}]


def solve(t=53):
    return 90 - 2 * (90 - t)


def check(t=53):
    # B = (1, 0), A = (−1, 0), D at angle s, C = (1/cos s, 0); turn s until ∠(tangent, DA) = t
    lo, hi = 0.0, math.pi / 2 - 1e-12
    for _ in range(100):
        s = (lo + hi) / 2
        D = (math.cos(s), math.sin(s))
        away, to_a = (-math.sin(s), math.cos(s)), (-1 - D[0], -D[1])
        angle = math.degrees(math.acos((away[0] * to_a[0] + away[1] * to_a[1]) / math.hypot(*to_a)))
        lo, hi = (s, hi) if angle > t else (lo, s)
    return math.degrees(math.atan2(D[1], 1 / D[0] - D[0]))
