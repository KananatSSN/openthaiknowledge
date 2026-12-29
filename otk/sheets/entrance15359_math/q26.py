"""ข้อ 26 — left of 0, f(x) = 1 and f(1) = 0; right of 0, f(x) = 0 and f(0) = 1. Both statements are true.

``left`` and ``right`` are the two values of f. The answer lists the true statements. ``check`` evaluates f(f(x)) near 0."""
PARAMS = {'left': 1, 'right': 0}
ANSWER = 'ก, ข'
VARIANTS = [{'left': 0, 'right': 1}, {'left': 0, 'right': 0}]


def solve(left=1, right=0):
    from_left = left if left <= 0 else right
    from_right = left if right <= 0 else right
    return ', '.join(n for n, t in (('ก', from_left == 0), ('ข', from_right == 1)) if t) or 'ไม่มี'


def check(left=1, right=0):
    def f(x):
        return left if x <= 0 else right
    first = all(f(f(-10.0 ** -k)) == 0 for k in range(3, 12))
    second = all(f(f(10.0 ** -k)) == 1 for k in range(3, 12))
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
