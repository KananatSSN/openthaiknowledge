"""ข้อ 1 — with ¬r, q → r forces q false and then ¬p → q forces p true, so [(¬p → q) ∧ (q → r) ∧ ¬r] → ¬p fails (option 4); the
others are resolution, contradiction, cases and chaining.

The answer is the option that is not a tautology. ``which`` lists the options considered. ``solve`` tries every assignment; ``check``
does the same in 0/1 arithmetic."""

PARAMS = {'which': (1, 2, 3, 4, 5)}
ANSWER = 4
VARIANTS = [{'which': (1, 2, 3)}, {'which': (4, 5)}, {'which': (2, 4)}]


def solve(which=(1, 2, 3, 4, 5)):
    imp = lambda a, b: (not a) or b
    opts = {1: lambda p, q, r: imp((q or p) and ((not q) or p), p),
            2: lambda p, q, r: imp(imp(p, q) and imp(p, not q), not p),
            3: lambda p, q, r: imp((q or r) and imp(q, p) and imp(r, p), p),
            4: lambda p, q, r: imp(imp(not p, q) and imp(q, r) and (not r), not p),
            5: lambda p, q, r: imp(((not q) or r) and ((not r) or p) and q, p)}
    from itertools import product
    bad = [k for k in which if not all(opts[k](*v) for v in product((False, True), repeat=3))]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(which=(1, 2, 3, 4, 5)):
    from itertools import product
    imp = lambda a, b: max(1 - a, b)
    opts = {1: lambda p, q, r: imp(min(max(q, p), max(1 - q, p)), p),
            2: lambda p, q, r: imp(min(imp(p, q), imp(p, 1 - q)), 1 - p),
            3: lambda p, q, r: imp(min(max(q, r), imp(q, p), imp(r, p)), p),
            4: lambda p, q, r: imp(min(imp(1 - p, q), imp(q, r), 1 - r), 1 - p),
            5: lambda p, q, r: imp(min(max(1 - q, r), max(1 - r, p), q), p)}
    bad = [k for k in which if min(opts[k](*v) for v in product((0, 1), repeat=3)) == 0]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
