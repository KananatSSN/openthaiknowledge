"""ข้อ 6 — y ≤ 2 − x² with y ≥ x² + 1 gives [1, 2]; with y ≤ x² − 1 the most is ½.

``check`` looks for an x² for each y."""
PARAMS = {'c': 2}                               # x² + y − c ≤ 0
ANSWER = '4'
VARIANTS = [{'c': 1}]


def solve(c=2):
    top, join = (c - 1) / 2, (1, c)
    return '4' if (top, join) == (0.5, (1, 2)) else 'ไม่มี'


def check(c=2):
    ys = [k / 4 for k in range(-20, 13)]
    out = {y for y in ys if any(s + y - c <= 0 and abs(y - s) >= 1 for s in (i / 8 for i in range(80)))}
    said = (lambda y: 1 <= y <= 2, lambda y: y <= 0, lambda y: y <= -1 or 0.5 <= y <= 1, lambda y: y <= 0.5 or 1 <= y <= 2)
    return ', '.join(str(i) for i, s in enumerate(said, 1) if {y for y in ys if s(y)} == out) or 'ไม่มี'
