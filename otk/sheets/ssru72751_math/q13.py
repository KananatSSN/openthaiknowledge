"""ข้อ 5.1 — α(2 5 6 4) = (2 5 6 3) and (1 4 2 3)β = (1 2 3 4) in S₆ (right to left): α = (2 5 6 3)(2 5 6 4)⁻¹ = (3 4),
β = (1 4 2 3)⁻¹(1 2 3 4); then (αβ)²⁰²¹ = (1 3)(2 4).

The answer is (αβ)^E as the image tuple of 1…6. ``solve`` solves the equations with inverses; ``check`` searches S₆ for α and β.
"""

from otk.sheets.ssru72745_math._grp import compose, cycle, inverse, symmetric

PARAMS = {"E": 2021}
ANSWER = (3, 4, 1, 2, 5, 6)
VARIANTS = [{"E": 1}, {"E": 2}, {"E": 2564}]


def _pow(a, k):
    out = tuple(range(6))
    for _ in range(k):
        out = compose(out, a)
    return out


def _order(a):
    k, x = 1, a
    while x != tuple(range(6)):
        x, k = compose(x, a), k + 1
    return k


def solve(E=2021):
    alpha = compose(cycle(6, 2, 5, 6, 3), inverse(cycle(6, 2, 5, 6, 4)))
    beta = compose(inverse(cycle(6, 1, 4, 2, 3)), cycle(6, 1, 2, 3, 4))
    ab = compose(alpha, beta)
    return tuple(v + 1 for v in _pow(ab, E % _order(ab)))


def check(E=2021):
    G = symmetric(6)
    alpha, = [a for a in G if compose(a, cycle(6, 2, 5, 6, 4)) == cycle(6, 2, 5, 6, 3)]
    beta, = [b for b in G if compose(cycle(6, 1, 4, 2, 3), b) == cycle(6, 1, 2, 3, 4)]
    ab = compose(alpha, beta)
    return tuple(v + 1 for v in _pow(ab, E % _order(ab)))
