"""ข้อ 18 — n(B ∪ C) = 18 − n(A only), and A only is 10 − 4 − 3 + n(A ∩ B ∩ C), least when the triple part is 0: 15.

``check`` runs through every size of the seven regions that fits."""
PARAMS = {'a': 10, 'ab': 4, 'ac': 3, 'union': 18}
ANSWER = 15
VARIANTS = [{'a': 6}, {'ab': 6, 'ac': 6}, {'a': 9, 'ab': 5, 'ac': 7, 'union': 20}]


def solve(a, ab, ac, union):
    triple = max(0, ab + ac - a)
    return union - (a - ab - ac + triple)


def check(a, ab, ac, union):
    best = None
    for t in range(min(ab, ac) + 1):
        only = a - ab - ac + t
        if only < 0:
            continue
        rest = union - a
        for bc in range(rest + 1):
            for b in range(rest - bc + 1):
                c = rest - bc - b
                assert only + (ab - t) + (ac - t) + t + bc + b + c == union
                best = max(best or 0, (ab - t) + (ac - t) + t + bc + b + c)
    return best
