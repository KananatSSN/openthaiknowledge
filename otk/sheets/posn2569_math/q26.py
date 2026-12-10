"""ข้อ 26 — rule 4 puts F after both D and A and before C; with B before A and E three places from A, the (first, third) pairs are
(D, A), (E, B) and (E, D).

The answer is the sorted tuple of pairs for rank gap g between E and A. ``solve`` places A, B, E first and fills the rest;
``check`` tries all orders."""

PARAMS = {'g': 3}
ANSWER = (("D", "A"), ("E", "B"), ("E", "D"))
VARIANTS = [{'g': 2}, {'g': 1}, {'g': 4}]
NOTE = "Rule 4 is read as printed: F after D and after A, before C. The bank digest's five pairs read it as D before F and A before C."


def solve(g=3):
    from itertools import permutations
    out = set()
    for a in range(6):
        for e in (a - g, a + g):
            if not 0 <= e < 6:
                continue
            for b in range(1, a):
                if b == e:
                    continue
                free = [i for i in range(6) if i not in (a, b, e)]
                for d, f, c in permutations(free, 3):
                    if d < f and a < f < c:
                        order = [None] * 6
                        for name, pos in (("A", a), ("B", b), ("E", e), ("D", d), ("F", f), ("C", c)):
                            order[pos] = name
                        out.add((order[0], order[2]))
    return tuple(sorted(out))


def check(g=3):
    from itertools import permutations
    out = set()
    for p in permutations("ABCDEF"):
        r = {x: i for i, x in enumerate(p)}
        if r["B"] != 0 and r["B"] < r["A"] and abs(r["E"] - r["A"]) == g and r["D"] < r["F"] and r["A"] < r["F"] < r["C"]:
            out.add((p[0], p[2]))
    return tuple(sorted(out))
