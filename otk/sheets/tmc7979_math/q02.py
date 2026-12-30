"""ข้อ 2 — Compare powers: 2⁵ > 5² gives √2 > ⁵√5 and 2³ < 3² gives √2 < ∛3.

``check`` sorts the numbers; roots holds (number, index)."""
PARAMS = {'roots': ((2, 2), (3, 3), (5, 5))}
ANSWER = (5, 2, 3)
VARIANTS = [{'roots': ((2, 2), (4, 3), (7, 5))}]


def solve(roots=((2, 2), (3, 3), (5, 5))):
    common = 1
    for _, k in roots:
        common *= k
    return tuple(n for _, n in sorted((n ** (common // k), n) for n, k in roots))


def check(roots=((2, 2), (3, 3), (5, 5))):
    return tuple(n for n, k in sorted(roots, key=lambda r: r[0] ** (1 / r[1])))

