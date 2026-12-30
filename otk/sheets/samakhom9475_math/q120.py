"""ข้อ 120 — x(x − 1)²(x + 1) = 0 has the roots −1, 0, 1, so U is one of 2³ − 1 = 7 sets.

``check`` finds the roots on a grid and lists the sets; coef holds the coefficients."""
from itertools import combinations

PARAMS = {'coef': (1, -1, -1, 1, 0)}
ANSWER = 7
VARIANTS = [{'coef': (1, 0, -5, 0, 4)}]


def solve(coef=(1, -1, -1, 1, 0)):
    # divide out whole roots one after another
    roots, rest = set(), list(coef)
    for r in [t for t in range(-6, 7) for _ in range(4)]:
        out = [rest[0]]
        for c in rest[1:]:
            out.append(c + r * out[-1])
        if len(rest) > 1 and out[-1] == 0:
            roots.add(r)
            rest = out[:-1]
    assert len(rest) == 1
    return 2 ** len(roots) - 1


def check(coef=(1, -1, -1, 1, 0)):
    zeros = [k / 8 for k in range(-80, 81) if sum(c * (k / 8) ** (4 - i) for i, c in enumerate(coef)) == 0]
    return sum(1 for n in range(1, len(zeros) + 1) for _ in combinations(zeros, n))
