"""ข้อ 139 — The series converges only for |x| < 1, where 1 + 1/(1 − x) = 0 would need x = 2: no solution.

``check`` looks for a root inside (−1, 1); e is the exponent of 2 on the right side."""
PARAMS = {'e': 0}
ANSWER = '∅'
VARIANTS = [{'e': 3}]


def solve(e=0):
    # 1/(1 − x) = e − 1
    if e == 1:
        return '∅'
    x = 1 - 1 / (e - 1)
    return f'{{{x:g}}}' if abs(x) < 1 else '∅'


def check(e=0):
    def total(x):
        s, power = 0, 1
        for _ in range(4000):
            s += power
            power *= x
        return 1 + s
    found = [k / 10 for k in range(-9, 10) if abs(total(k / 10) - e) < 1e-9]
    # 1 + s is above 3/2 everywhere in (−1, 1)
    assert min(total(k / 100) for k in range(-99, 100)) > 1.5
    return '{' + ', '.join(f'{x:g}' for x in found) + '}' if found else '∅'
