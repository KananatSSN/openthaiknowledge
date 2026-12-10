"""ข้อ 16 — with AM/AC = CN/CE = r, B, M, N are collinear exactly when r = 1/√3; then ∠BND = 120°.

The answer is ∠BND. ``solve`` uses r = 1/√3; ``check`` finds r by bisection on collinearity. Both measure the angle in coordinates."""

PARAMS = {'s': 1.0}
ANSWER = 120.0
VARIANTS = [{'s': 2.0}, {'s': 0.5}, {'s': 3.0}]
TOL = 1e-9
NOTE = "The hexagon's size does not change the angle; the parameter scales the figure."


def solve(s=1.0):
    import math
    P = {k: (s * math.cos(math.radians(a)), s * math.sin(math.radians(a))) for k, a in zip("ABCDEF", (120, 60, 0, -60, -120, 180))}
    r = 1 / math.sqrt(3)
    lerp = lambda X, Y, t: (X[0] + t * (Y[0] - X[0]), X[1] + t * (Y[1] - X[1]))
    N = lerp(P["C"], P["E"], r)
    u, w = (P["B"][0] - N[0], P["B"][1] - N[1]), (P["D"][0] - N[0], P["D"][1] - N[1])
    return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))


def check(s=1.0):
    import math
    P = {k: (s * math.cos(math.radians(a)), s * math.sin(math.radians(a))) for k, a in zip("ABCDEF", (120, 60, 0, -60, -120, 180))}
    lerp = lambda X, Y, t: (X[0] + t * (Y[0] - X[0]), X[1] + t * (Y[1] - X[1]))
    def cross(t):
        M, N = lerp(P["A"], P["C"], t), lerp(P["C"], P["E"], t)
        return (M[0] - P["B"][0]) * (N[1] - P["B"][1]) - (M[1] - P["B"][1]) * (N[0] - P["B"][0])
    lo, hi = 0.01, 0.99
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if cross(lo) * cross(m) > 0 else (lo, m)
    N = lerp(P["C"], P["E"], lo)
    u, w = (P["B"][0] - N[0], P["B"][1] - N[1]), (P["D"][0] - N[0], P["D"][1] - N[1])
    return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
