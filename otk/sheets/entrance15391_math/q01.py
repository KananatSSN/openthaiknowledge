"""ข้อ 1 — With truth values 0 and 1, |a − b| + ab is 1 exactly when a or b is 1, and ab when both are.

``check`` runs through the four rows of the truth table."""
PARAMS = {'c': 1}                               # |f(p) − f(q)| + c·f(p)f(q)
ANSWER = '(1), (2)'
VARIANTS = [{'c': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(c=1):
    return _label(c == 1, True)


def check(c=1):
    B = [(a, b) for a in (0, 1) for b in (0, 1)]
    return _label(all(max(a, b) == abs(a - b) + c * a * b for a, b in B), all(min(a, b) == a * b for a, b in B))
