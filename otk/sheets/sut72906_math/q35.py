"""ข้อ 35 — เส้นตัดของระนาบ 8x − y + 4z = 10 และ 4x + 4y − 7z = −4: direction n₁ × n₂ = ⟨−9, 72, 36⟩ ∥ ⟨1, −8, −4⟩,
through (1, −2, 0): option 2. The answer is the tuple of options that describe this line.

``solve`` tests the direction against n₁ × n₂ and the point against both equations; ``check`` substitutes two points of
each option into both planes.
"""

from otk.sheets.sut72895_math._vec import cross, parallel

OPTIONS = {1: ((1, -2, 0), (-1, -8, -4)), 2: ((1, -2, 0), (1, -8, -4)), 3: ((1, -2, 0), (1, -8, 4)),
           4: ((-1, 2, 0), (-1, -8, -4)), 5: ((-1, 2, 0), (1, -8, -4))}
PARAMS = {"n1": (8.0, -1.0, 4.0), "e1": 10.0, "n2": (4.0, 4.0, -7.0), "e2": -4.0}
ANSWER = (2,)
VARIANTS = [{"e1": -10.0, "e2": 4.0}, {"e1": 0.0, "e2": 0.0}, {"e2": 0.0}]


def _on(n, e, p):
    return abs(sum(a * b for a, b in zip(n, p)) - e) < 1e-9


def solve(n1=(8.0, -1.0, 4.0), e1=10.0, n2=(4.0, 4.0, -7.0), e2=-4.0):
    d = cross(n1, n2)
    return tuple(k for k, (p, v) in OPTIONS.items() if parallel(v, d) and _on(n1, e1, p) and _on(n2, e2, p))


def check(n1=(8.0, -1.0, 4.0), e1=10.0, n2=(4.0, 4.0, -7.0), e2=-4.0):
    out = []
    for k, (p, v) in OPTIONS.items():
        pts = [p, tuple(a + 2.5 * b for a, b in zip(p, v))]
        if all(_on(n1, e1, q) and _on(n2, e2, q) for q in pts):
            out.append(k)
    return tuple(out)
