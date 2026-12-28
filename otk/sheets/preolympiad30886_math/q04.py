"""ข้อ 4 — The largest negative integer is −1; naturals start at 1, and integers have no least member.

Option ค claims ``top`` is the largest negative integer. ``check`` looks at growing ranges."""

PARAMS = {'top': -1}
ANSWER = 'ค'
VARIANTS = [{'top': -2}, {'top': -10}, {'top': -3}]


def solve(top=-1):
    # nothing lies between top and 0 exactly when top + 1 is 0; every integer n has n − 2 below it
    truth = {'ก': 0 >= 1, 'ข': 1 <= 1 - 1, 'ค': top < 0 and top + 1 == 0, 'ง': 2 <= 2 - 2}
    return ', '.join(k for k, t in truth.items() if t) or 'ไม่มี'


def check(top=-1):
    a, b = range(-40, 41), range(-90, 91)

    def same(pick, keep, value):
        return all(pick(n for n in r if keep(n)) == value for r in (a, b))

    truth = {'ก': same(min, lambda n: n > 0, 0), 'ข': same(min, lambda n: True, 1),
             'ค': same(max, lambda n: n < 0, top), 'ง': same(min, lambda n: n % 2 == 0, 2)}
    return ', '.join(k for k, t in truth.items() if t) or 'ไม่มี'
