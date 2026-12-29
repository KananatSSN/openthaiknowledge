"""ข้อ 13 — the statement is true, and only (~p ∨ r) → (q ∧ ~r), with a false first part, is true too.

``check`` evaluates everything with p true, q and r false."""
PARAMS = {'values': (True, False, False)}
ANSWER = '3'
VARIANTS = [{'values': (True, True, False)}, {'values': (False, False, True)}]


def _imp(a, b):
    return not a or b


def solve(values=(True, False, False)):
    p, q, r = values
    goal = _imp(p, not q) or (r and not p)
    # the options simplified
    options = ((r or p) and (q or r), (q and not r) == (p or not q), (p and not r) or (q and not r),
               _imp(p, q) or q != r)
    return ', '.join(str(i) for i, v in enumerate(options, 1) if bool(v) == bool(goal))


def check(values=(True, False, False)):
    p, q, r = values
    goal = _imp(p, not q) or (r and not p)
    options = (_imp(not r, p) and (q or r), (q and not r) == _imp(not p, not q), _imp(not p or r, q and not r),
               _imp(p, q) or (not r) == q)
    return ', '.join(str(i) for i, v in enumerate(options, 1) if bool(v) == bool(goal))
