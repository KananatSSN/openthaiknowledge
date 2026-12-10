"""ข้อ 18 — the big cube's face is 225 (side 15) and the small one's 25 (side 5): 3³ = 27 small cubes.

The answer is the number of cubes. ``check`` searches the sides."""

PARAMS = {'big': 1350, 'small': 150}
ANSWER = 27
VARIANTS = [{'big': 2400}, {'small': 54, 'big': 1350}, {'big': 3750, 'small': 150}]


def solve(big=1350, small=150):
    import math
    s1, s2 = math.isqrt(big // 6), math.isqrt(small // 6)
    return (s1 // s2) ** 3


def check(big=1350, small=150):
    s1 = next(s for s in range(1, 1000) if 6 * s * s == big)
    s2 = next(s for s in range(1, 1000) if 6 * s * s == small)
    return sum(1 for x in range(0, s1, s2) for y in range(0, s1, s2) for z in range(0, s1, s2))
