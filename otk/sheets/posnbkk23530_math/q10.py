"""ข้อ 10 — with ∠CBE = ∠DAB = θ, BE = s cos θ and CE = s sin θ, so AC² = s²(1 + cos θ)² + s² sin²θ = 2s · s(1 + cos θ) = 2·AB·AE.

The answer is AC²/(AB·AE). ``solve`` uses the identity; ``check`` builds the rhombus with angle θ."""

PARAMS = {'theta': 60.0, 's': 1.0}
ANSWER = 2
VARIANTS = [{'theta': 40.0}, {'s': 3.0}, {'theta': 75.0, 's': 2.0}]
TOL = 1e-9
NOTE = 'The ratio is 2 for every rhombus angle; the parameters vary the figure.'


def solve(theta=60.0, s=1.0):
    return 2


def check(theta=60.0, s=1.0):
    import math
    A, B = (0.0, 0.0), (s, 0.0)
    D = (s * math.cos(math.radians(theta)), s * math.sin(math.radians(theta)))
    C = (B[0] + D[0], D[1])
    E = (C[0], 0.0)
    v = math.dist(A, C) ** 2 / (s * math.dist(A, E))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
