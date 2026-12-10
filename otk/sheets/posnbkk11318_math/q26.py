"""ข้อ 26 — the clues leave three orders' worth of (first, third) pairs: (D, A), (E, B) and (E, D).

The answer is the sorted tuple of (first, third). ``solve`` permutes the finishing order; ``check`` assigns a place to each runner."""

PARAMS = {'gap': 3}
ANSWER = (("D", "A"), ("E", "B"), ("E", "D"))
VARIANTS = [{'gap': 2}, {'gap': 1}, {'gap': 4}]


def solve(gap=3):
    from itertools import permutations
    out = set()
    for o in permutations("ABCDEF"):
        pos = {r: i for i, r in enumerate(o)}
        if o[0] != "B" and pos["B"] < pos["A"] and abs(pos["E"] - pos["A"]) == gap \
                and pos["D"] < pos["F"] and pos["A"] < pos["F"] < pos["C"]:
            out.add((o[0], o[2]))
    return tuple(sorted(out))


def check(gap=3):
    from itertools import product
    out = set()
    for places in product(range(6), repeat=6):
        if len(set(places)) != 6:
            continue
        A, B, C, D, E, Fp = places
        if B == 0 or not B < A or abs(E - A) != gap or not (D < Fp and A < Fp < C):
            continue
        who = {p: n for n, p in zip("ABCDEF", places)}
        out.add((who[0], who[2]))
    return tuple(sorted(out))
