"""ข้อ 2 — read as printed, ก fails: f(0) = 0 on D_f = {0} and g(0) = 1 on D_g = {0} give R_f ∩ D_g ≠ ∅, yet f ∘ g is
defined nowhere (the right condition is R_g ∩ D_f ≠ ∅). ข, ค and ง are the definitions of one-to-one, of fg and of the inverse:
3 statements are true.

The answer is the number of true statements among ``which``. ``solve`` uses the named counterexample; ``check`` tries every partial
function on a set of ``size`` points."""

PARAMS = {'which': ('ก', 'ข', 'ค', 'ง'), 'size': 2}
ANSWER = 3
VARIANTS = [{'which': ('ก', 'ข')}, {'size': 3}, {'which': ('ข', 'ค', 'ง'), 'size': 3}]


def solve(which=('ก', 'ข', 'ค', 'ง'), size=2):
    f, g = {0: 0}, {0: 1}
    comp = {x: f[g[x]] for x in g if g[x] in f}
    ka = not (set(f.values()) & set(g) and not comp)
    truth = {"ก": ka, "ข": True, "ค": True, "ง": True}
    return sum(truth[w] for w in which)


def check(which=('ก', 'ข', 'ค', 'ง'), size=2):
    from itertools import product
    pts = list(range(size))
    funcs = []
    for vals in product([None] + pts, repeat=size):
        funcs.append({x: v for x, v in zip(pts, vals) if v is not None})
    ok = {"ก": True, "ข": True, "ค": True, "ง": True}
    for f in funcs:
        one = len(set(f.values())) == len(f)
        for x in f:
            for y in f:
                if one and f[x] == f[y] and x != y:
                    ok["ข"] = False
        if one:
            inv = {v: x for x, v in f.items()}
            ok["ง"] &= all(f[inv[y]] == y for y in f.values())
        for g in funcs:
            comp = {x: f[g[x]] for x in g if g[x] in f}
            if set(f.values()) & set(g) and not comp:
                ok["ก"] = False
            prod_ = {x: f[x] * g[x] for x in set(f) & set(g)}
            ok["ค"] &= all(prod_[x] == f[x] * g[x] for x in prod_)
    return sum(ok[w] for w in which)
