"""ข้อ 2 — p is true and q is false, so ~p ∨ q is false; only p ∨ ~q is true.

``check`` tests p and q on many numbers."""
PARAMS = {'two_way': True}                      # q: "if and only if", or just "x ≥ 2 gives |x| ≥ 2"
ANSWER = '4'
VARIANTS = [{'two_way': False}]


def solve(two_way=True):
    return '4' if two_way else '1, 3'


def check(two_way=True):
    v = [k / 2 for k in range(-8, 9)]
    p = all(a > b for a in v for b in v for c in v if a + c > b + c)
    q = all((abs(x) >= 2) == (x >= 2) if two_way else (abs(x) >= 2 or not x >= 2) for x in v)
    goal = not p or q
    return ', '.join(str(i) for i, t in enumerate((not p and q, p and q, not (p or q), p or not q), 1) if t != goal)
