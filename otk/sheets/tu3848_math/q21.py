"""ข้อ 21 — with k = ab + bc + ca, a² = 378 − k, b² = 414 − k and c² = 483 − k; k = 314 gives 8, 10, 13 (and 80 + 130 + 104 = 314),
so a² + b² + c² = 1275 − 3k = 333.

The answer is a² + b² + c². ``solve`` searches k for perfect squares; ``check`` solves for k by bisection in floats."""

PARAMS = {'r': (378, 414, 483)}
ANSWER = 333
VARIANTS = [{'r': (12, 15, 20)}, {'r': (56, 63, 72)}, {'r': (306, 425, 450)}]
TOL = 1e-6


def solve(r=(378, 414, 483)):
    import math
    for k in range(0, min(r)):
        sq = [x - k for x in r]
        rt = [math.isqrt(s) for s in sq]
        if all(t * t == s for t, s in zip(rt, sq)) and rt[0] * rt[1] + rt[1] * rt[2] + rt[2] * rt[0] == k:
            return sum(sq)
    return None


def check(r=(378, 414, 483)):
    import math
    g = lambda k: sum(math.sqrt(r[i] - k) * math.sqrt(r[(i + 1) % 3] - k) for i in range(3)) - k
    lo, hi = 0.0, min(r) - 1e-12
    for _ in range(200):
        mid = (lo + hi) / 2
        if g(mid) > 0:
            lo = mid
        else:
            hi = mid
    v = sum(r) - 3 * lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
