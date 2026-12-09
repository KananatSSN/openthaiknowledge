"""ข้อ 1 — the argument p, q ∴ r → s being valid means (p ∧ q) → (r → s) holds, i.e. p ∧ q ∧ r → s; option 3, (q ∧ r) → (p → s), says
the same, and each other option fails on some assignment that keeps the argument valid.

The answer is the option's number. Each option (a, b, c, d) reads (a ∧ b) → (c → d) over p, q, r, s = 0-3. ``solve`` tests every
assignment the argument allows; ``check`` compares the clauses (an implied clause contains the premise's literals)."""

PARAMS = {'prem': (0, 1), 'concl': (2, 3), 'opts': ((0, 2, 3, 1), (0, 3, 1, 2), (1, 2, 0, 3), (1, 3, 2, 0), (2, 3, 0, 1))}
ANSWER = 3
VARIANTS = [{'prem': (0, 3), 'concl': (1, 2)}, {'prem': (2, 3), 'concl': (0, 1)}, {'prem': (1, 3), 'concl': (2, 0)}]


def solve(prem=(0, 1), concl=(2, 3), opts=((0, 2, 3, 1), (0, 3, 1, 2), (1, 2, 0, 3), (1, 3, 2, 0), (2, 3, 0, 1))):
    from itertools import product
    imp = lambda a, b: (not a) or b
    good = []
    for i, (a, b, c, d) in enumerate(opts):
        ok = all(imp(v[a] and v[b], imp(v[c], v[d])) for v in product((False, True), repeat=4)
                 if imp(v[prem[0]] and v[prem[1]], imp(v[concl[0]], v[concl[1]])))
        if ok:
            good.append(i + 1)
    return good[0] if len(good) == 1 else tuple(good)


def check(prem=(0, 1), concl=(2, 3), opts=((0, 2, 3, 1), (0, 3, 1, 2), (1, 2, 0, 3), (1, 3, 2, 0), (2, 3, 0, 1))):
    base = {("not", prem[0]), ("not", prem[1]), ("not", concl[0]), ("is", concl[1])}
    good = [i + 1 for i, (a, b, c, d) in enumerate(opts) if base <= {("not", a), ("not", b), ("not", c), ("is", d)}]
    return good[0] if len(good) == 1 else tuple(good)
