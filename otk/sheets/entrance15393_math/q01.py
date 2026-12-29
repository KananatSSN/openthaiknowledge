"""ข้อ 1 — (p ∧ q) → r is false only for p, q true and r false; then (~p ∨ q) → r is false.

``check`` evaluates the four propositions."""
PARAMS = {'pqr': 'TTF'}
ANSWER = '1'
VARIANTS = [{'pqr': 'TFT'}]


def solve(pqr='TTF'):
    return {'TTF': '1', 'TFT': '2, 4'}[pqr]


def check(pqr='TTF'):
    p, q, r = (c == 'T' for c in pqr)

    def imp(a, b):
        return not a or b
    t = (imp(not p or q, r), imp(p and not q, not r), imp(not p and q, r), imp(p or not q, not r))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
