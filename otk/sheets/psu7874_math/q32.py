"""ข้อ 32 — with every truth value equally likely, the options are true with probabilities 1/2, 1/2, at most 1/2, 5/8 and 11/16;
{[(p ↔ q) ∧ r] ∨ s} → t is the most likely (option 5).

The answer is the most likely option. ``which`` lists those considered. ``solve`` counts assignments; ``check`` uses 0/1
arithmetic."""

PARAMS = {'which': (1, 2, 3, 4, 5)}
ANSWER = 5
VARIANTS = [{'which': (1, 2, 3, 4)}, {'which': (1, 3)}, {'which': (2, 4)}]


def solve(which=(1, 2, 3, 4, 5)):
    from itertools import product
    imp = lambda a, b: (not a) or b
    opts = {1: lambda p, q, r, s, t: imp((p or q) and r, s) == t, 2: lambda p, q, r, s, t: imp((p and q) or r, s) == t,
            3: lambda p, q, r, s, t: (imp(p or q, r) == s) and t, 4: lambda p, q, r, s, t: ((imp(p, q) == r) and s) or t,
            5: lambda p, q, r, s, t: imp(((p == q) and r) or s, t)}
    cnt = {k: sum(opts[k](*v) for v in product((False, True), repeat=5)) for k in which}
    top = max(cnt.values())
    good = [k for k in which if cnt[k] == top]
    return good[0] if len(good) == 1 else tuple(good)


def check(which=(1, 2, 3, 4, 5)):
    from itertools import product
    imp = lambda a, b: max(1 - a, b)
    iff = lambda a, b: 1 - abs(a - b)
    opts = {1: lambda p, q, r, s, t: iff(imp(min(max(p, q), r), s), t), 2: lambda p, q, r, s, t: iff(imp(max(min(p, q), r), s), t),
            3: lambda p, q, r, s, t: min(iff(imp(max(p, q), r), s), t), 4: lambda p, q, r, s, t: max(min(iff(imp(p, q), r), s), t),
            5: lambda p, q, r, s, t: imp(max(min(iff(p, q), r), s), t)}
    cnt = {k: sum(opts[k](*v) for v in product((0, 1), repeat=5)) for k in which}
    top = max(cnt.values())
    good = [k for k in which if cnt[k] == top]
    return good[0] if len(good) == 1 else tuple(good)
