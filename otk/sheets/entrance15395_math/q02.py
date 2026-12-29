"""ข้อ 2 — p, q and r are all false; statement 4 ends in … ∧ q and ~p → r is false, so it is false.

``check`` evaluates them, with both ways of grouping a mixed ∨ and ∧."""
PARAMS = {'pqr': 'FFF'}
ANSWER = '4'
VARIANTS = [{'pqr': 'FTF'}]


def solve(pqr='FFF'):
    return {'FFF': '4', 'FTF': 'ไม่มี'}[pqr]


def check(pqr='FFF'):
    p, q, r = (c == 'T' for c in pqr)

    def imp(a, b):
        return not a or b
    three = {(imp(p, q) and imp(r, q)) or not p, imp(p, q) and (imp(r, q) or not p)}
    four = {(imp(not p, r) or imp(q, not p)) and q, imp(not p, r) or (imp(q, not p) and q)}
    if len(three) > 1 or len(four) > 1:
        return None
    t = (imp(not p or q, not (r and q)), imp(p and not q, r and q), three.pop(), four.pop())
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
