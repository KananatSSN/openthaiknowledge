"""ข้อ 9 — For a > 0 the nth root undoes the nth power both ways, and |a| = a, so both statements are right.

``positive`` is the sign of a: for a < 0 the root in (ก) is not a real number. The answer lists the right statements.
``check`` works out both sides for several a and n."""
PARAMS = {'positive': True}
ANSWER = 'ก, ข'
VARIANTS = [{'positive': False}]


def solve(positive=True):
    return 'ก, ข' if positive else 'ข'


def check(positive=True):
    true = {'ก': True, 'ข': True}
    for size in (0.5, 1, 3, 7.25):
        a = size if positive else -size
        for n in (2, 4, 6):
            root = a ** (1 / n)      # a complex number when a < 0
            if isinstance(root, complex) or abs(root ** n - abs(a)) > 1e-9:
                true['ก'] = False
            if abs((a ** n) ** (1 / n) - abs(a)) > 1e-9:
                true['ข'] = False
    return ', '.join(k for k, t in true.items() if t)
