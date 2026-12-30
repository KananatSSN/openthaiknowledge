"""ข้อ 10 — y = −2(x − 4)² − 6 has its top at (4, −6), and −2x² + 15x − 38 = 0 has no real root: only statement 1 holds.

``check`` tabulates the curve; c is the 38."""
PARAMS = {'c': 38}
ANSWER = '1'
VARIANTS = [{'c': 20}]


def solve(c=38):
    return ', '.join(k for k, ok in (('1', 32 - c == -6), ('2', 225 - 8 * c > 0)) if ok) or 'ไม่มี'


def check(c=38):
    xs = [k / 16 for k in range(-160, 321)]
    y = [-2 * x * x + 16 * x - c for x in xs]
    gap = [v - x for v, x in zip(y, xs)]
    meets = sum(g == 0 for g in gap) + sum(a * b < 0 for a, b in zip(gap, gap[1:]))
    return ', '.join(k for k, ok in (('1', max(y) == -6 and xs[y.index(max(y))] == 4), ('2', meets == 2)) if ok) or 'ไม่มี'
