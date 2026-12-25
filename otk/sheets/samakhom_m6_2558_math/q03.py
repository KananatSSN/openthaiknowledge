"""ข้อ 3 — x/(1 + |x|) rises all the way; choices 2 and 4 are even functions, and choice 1 is 1 on all of [0, 1].

``signed`` says for choices 2, 3 and 4 whether the top is x and not |x|. The answer lists the one-to-one functions. ``check`` compares
values on a grid."""
from fractions import Fraction

PARAMS = {'signed': (False, True, False)}
ANSWER = (3,)
VARIANTS = [{'signed': (True, False, False)}, {'signed': (True, True, True)}, {'signed': (False, False, False)}]


def solve(signed):
    return tuple(i for i, s in enumerate(signed, 2) if s)


def check(signed):
    X = [Fraction(k, 4) for k in range(-40, 41)]
    top = [(lambda x: x) if s else abs for s in signed]
    size = lambda v: v * abs(v)                           # keeps the order, and makes choice 2 exact
    F = (lambda x: abs(x - 1) + abs(x), lambda x: size(top[0](x)) / (1 + x * x),
         lambda x: top[1](x) / (1 + abs(x)), lambda x: 2 * top[2](x) / (abs(x) + 1))
    return tuple(i for i, f in enumerate(F, 1) if len({f(x) for x in X}) == len(X))
