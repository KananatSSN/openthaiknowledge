"""ข้อ 1 — Only F F gives T, so p ∗ q is ~(p ∨ q) = ~(~p → q).

``check`` compares truth tables."""
PARAMS = {'rows': 'FFFT'}                       # p ∗ q for TT, TF, FT, FF
ANSWER = '1'
VARIANTS = [{'rows': 'TFFF'}, {'rows': 'TTTF'}]


def solve(rows='FFFT'):
    return {'FFFT': '1', 'TTTF': '2', 'TFFF': '3', 'FTTT': '4'}[rows]


def check(rows='FFFT'):
    def imp(a, b):
        return not a or b
    opts = (lambda p, q: not imp(not p, q), lambda p, q: imp(not p, q), lambda p, q: not imp(q, not p), lambda p, q: imp(q, not p))
    B = ((True, True), (True, False), (False, True), (False, False))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if ''.join('T' if o(*b) else 'F' for b in B) == rows)
