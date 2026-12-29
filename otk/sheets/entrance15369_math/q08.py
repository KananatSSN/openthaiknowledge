"""ข้อ 8 — ก 6 * 1 = 0, not 6; ข 4x leaves 0, 4 or 2.

``check`` works the products out."""
PARAMS = {'top': 7, 'n': 6}
ANSWER = 'ข'
VARIANTS = [{'top': 5}, {'top': 0}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(top=7, n=6):
    return _label(top < n, top >= 2)


def check(top=7, n=6):
    S = range(top + 1)
    return _label(all(x * 1 % n == x for x in S), {4 * x % n for x in S} == {0, 2, 4})
