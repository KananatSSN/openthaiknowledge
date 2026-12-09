"""ข้อ 14 — (1 2)α(2 3) = (2 4) in S₄ gives α = (1 2)(2 4)(2 3) = (1 2 3 4), of order 4, so α²⁵⁶⁶ = α² = (1 3)(2 4).

The answer is α^E as the image tuple of 1…4. ``solve`` takes α = (1 2)(2 4)(2 3) (right to left) and reduces E mod 4; ``check`` searches
S₄ for α and multiplies E mod ∘(α) times.
"""

from otk.sheets.ssru72745_math._grp import compose, cycle, inverse, symmetric

PARAMS = {"E": 2566}
ANSWER = (3, 4, 1, 2)
VARIANTS = [{"E": 1}, {"E": 2567}, {"E": 4}]


def _pow(a, k):
    out = tuple(range(4))
    for _ in range(k):
        out = compose(out, a)
    return out


def solve(E=2566):
    alpha = compose(compose(inverse(cycle(4, 1, 2)), cycle(4, 2, 4)), inverse(cycle(4, 2, 3)))
    return tuple(v + 1 for v in _pow(alpha, E % 4))


def check(E=2566):
    t12, t23, t24 = cycle(4, 1, 2), cycle(4, 2, 3), cycle(4, 2, 4)
    alpha, = [a for a in symmetric(4) if compose(compose(t12, a), t23) == t24]
    k, x = 1, alpha
    while x != tuple(range(4)):
        x, k = compose(x, alpha), k + 1
    return tuple(v + 1 for v in _pow(alpha, E % k))
