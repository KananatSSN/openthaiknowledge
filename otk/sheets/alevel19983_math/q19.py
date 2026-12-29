"""ข้อ 19 — f falls from (0, 5) through (2, 0) to (4, −2); g is f moved right by 1 and h is f moved up by 2, so ก and ค hold.

The answer lists the correct statements. ``check`` evaluates the moved graphs."""

PARAMS = {'right': 1, 'up': 2}
ANSWER = 'ก, ค'
VARIANTS = [{'right': -1}, {'up': 1}, {'right': 0, 'up': 3}]


def solve(right=1, up=2):
    return ', '.join(k for k, t in (('ก', 0 + right <= 1 and 5 <= 4 + right),
                                    ('ข', 2 + right == 1), ('ค', 5 + up == 7)) if t) or 'ไม่มี'


def check(right=1, up=2):
    def f(x):
        if 0 <= x <= 2:
            return 5 - 2.5 * x
        return 2 - x if 2 < x <= 4 else None
    g = [f(1 + i / 10 - right) for i in range(41)]
    first = None not in g and all(a > b for a, b in zip(g, g[1:]))
    return ', '.join(k for k, t in (('ก', first), ('ข', f(1 - right) == 0), ('ค', f(0) + up == 7)) if t) or 'ไม่มี'
