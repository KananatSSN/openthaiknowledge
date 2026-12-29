"""ข้อ 13 — every P(x) holds and no ~Q(x) does, so both are true for every x.

``check`` looks at small worlds that make the statement false."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '4'
VARIANTS = [{'ask': False}]


def _options(world):
    return (any(p and not q for p, q in world), any(not p or not q for p, q in world),
            all(not p or not q for p, q in world), all(not p or q for p, q in world))


def solve(ask=True):
    return ', '.join(str(i) for i, v in enumerate(_options([(True, True)]), 1) if v == ask)


def check(ask=True):
    left = {1, 2, 3, 4}
    for world in product(product((True, False), repeat=2), repeat=3):
        if all(p for p, _ in world) and not any(not q for _, q in world):
            left &= {i for i, v in enumerate(_options(world), 1) if v == ask}
    return ', '.join(map(str, sorted(left)))
