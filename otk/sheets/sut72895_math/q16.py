"""ข้อ 16 — ระนาบผ่าน P₁(2, 2, 0), P₂(−1, 0, 2), P₃(0, 4, 3): normal (P₂ − P₁) × (P₃ − P₁) = ⟨−10, 5, −10⟩, plane
2x − y + 2z = 2. Options 1–3 are multiples of it, so all are right (option 4). The answer is the tuple of true options.

``solve`` compares each option with the normal-form plane; ``check`` substitutes the three points.
"""

from ._opts import with_all
from ._vec import cross, dot, parallel, sub

OPTIONS = {1: ((2.0, -1.0, 2.0), 2.0), 2: ((4.0, -2.0, 4.0), 4.0), 3: ((20.0, -10.0, 20.0), 20.0)}
PARAMS = {"p1": (2.0, 2.0, 0.0), "p2": (-1.0, 0.0, 2.0), "p3": (0.0, 4.0, 3.0)}
ANSWER = (1, 2, 3, 4)
VARIANTS = [{"p1": (1.0, 2.0, 1.0)}, {"p3": (2.0, 1.0, 0.0)}, {"p2": (0.0, 1.0, 1.0), "p3": (2.0, 2.0, 2.0)}]


def solve(p1=(2.0, 2.0, 0.0), p2=(-1.0, 0.0, 2.0), p3=(0.0, 4.0, 3.0)):
    n = cross(sub(p2, p1), sub(p3, p1))
    d = dot(n, p1)
    good = []
    for k, (m, e) in OPTIONS.items():
        if parallel(n, m):
            ratio = next(a / b for a, b in zip(m, n) if b != 0)
            if abs(e - ratio * d) < 1e-9:
                good.append(k)
    return with_all(good)


def check(p1=(2.0, 2.0, 0.0), p2=(-1.0, 0.0, 2.0), p3=(0.0, 4.0, 3.0)):
    return with_all([k for k, (m, e) in OPTIONS.items()
                     if all(abs(sum(a * b for a, b in zip(m, p)) - e) < 1e-9 for p in (p1, p2, p3))])
