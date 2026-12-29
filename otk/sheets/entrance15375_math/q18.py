"""ข้อ 18 — (ก) −2/(2 − √2) = −(2 + √2) is right; (ข) a² − 1 = a + 5 has a = 3 as well as −2.

``claim`` holds the values of a that (ข) allows. The answer lists the true statements. ``check`` evaluates near the points."""
from math import sqrt

PARAMS = {'claim': (-2,)}
ANSWER = 'ก'
VARIANTS = [{'claim': (-2, 3)}]


def solve(claim=(-2,)):
    d = sqrt(1 + 4 * 6)                 # a² − a − 6 = 0
    roots = {(1 - d) / 2, (1 + d) / 2}
    first = abs(-2 / (2 - sqrt(2)) - (-2 - sqrt(2))) < 1e-9
    return ', '.join(n for n, t in (('ก', first), ('ข', roots == set(claim))) if t) or 'ไม่มี'


def check(claim=(-2,)):
    near = [(x - 4) / (2 - sqrt(x)) for x in (2 - 1e-7, 2 + 1e-7)]
    first = all(abs(v + 2 + sqrt(2)) < 1e-5 for v in near)
    joins = []
    for a in (k / 4 for k in range(-40, 41)):
        def f(x, a=a):
            return x * x - 1 if x > a else x + 5
        if abs(f(a + 1e-9) - f(a)) < 1e-6:
            joins.append(a)
    return ', '.join(n for n, t in (('ก', first), ('ข', joins == sorted(claim))) if t) or 'ไม่มี'
