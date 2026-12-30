"""ข้อ 11 — |PF₁ − PF₂| = 2a = 10, so PF₂ = 13.

No point of the hyperbola is nearer to a focus than √93 − 5 ≈ 4.6; the answer follows from the definition alone. ``check``
confirms the constant difference at points of the curve; a2 is the 25."""
from math import hypot, sqrt

PARAMS = {'a2': 25}
ANSWER = 13
VARIANTS = [{'a2': 16}]


def solve(a2=25):
    return 3 + 2 * a2 ** 0.5


def check(a2=25):
    c, gaps = sqrt(a2 + 68), set()
    for y in (0, 3, 10, -25):
        x = sqrt(a2 * (1 + y * y / 68))
        gaps.add(round(hypot(x + c, y) - hypot(x - c, y), 6))
    assert len(gaps) == 1
    d = gaps.pop()
    return max(3 + d, 3 - d)
