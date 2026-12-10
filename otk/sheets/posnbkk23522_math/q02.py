"""ข้อ 2 — u = √(a + b), v = √(a − b): u + v = 5 and uv = 6, so {u, v} = {3, 2}: a = 13/2, b = ±5/2 and a² + 3b² = 61.

The answer is a² + 3b² for u + v = s and (a + b)(a − b) = P. ``check`` solves the system numerically."""

PARAMS = {'s': 5, 'P': 36}
ANSWER = 61
VARIANTS = [{'s': 7}, {'P': 16}, {'s': 6, 'P': 64}]
TOL = 1e-6


def solve(s=5, P=36):
    import math
    uv = math.sqrt(P)
    d = math.sqrt(s * s - 4 * uv)
    u, v = (s + d) / 2, (s - d) / 2
    a, b = (u * u + v * v) / 2, (u * u - v * v) / 2
    v_ = a * a + 3 * b * b
    return int(round(v_)) if abs(v_ - round(v_)) < 1e-9 else v_


def check(s=5, P=36):
    import math
    hits = set()
    for i in range(1, 4000):
        u = i * s / 4000
        v = s - u
        if abs(u * v - math.sqrt(P)) < 1e-9 or (i < 3999 and (u * v - math.sqrt(P)) * ((u + s / 4000) * (v - s / 4000) - math.sqrt(P)) < 0):
            lo, hi = u, u + s / 4000
            f = lambda x: x * (s - x) - math.sqrt(P)
            for _ in range(100):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
            u = lo
            v = s - u
            a, b = (u * u + v * v) / 2, (u * u - v * v) / 2
            hits.add(round(a * a + 3 * b * b, 6))
    assert len(hits) == 1
    v_ = hits.pop()
    return int(round(v_)) if abs(v_ - round(v_)) < 1e-6 else v_
