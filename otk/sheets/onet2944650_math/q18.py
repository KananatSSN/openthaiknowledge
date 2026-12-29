"""ข้อ 18 — f(x) = −(x − 2)² − 2, so the greatest value is −2.

``check`` evaluates f on a grid."""
PARAMS = {'c': -6}
ANSWER = 2
VARIANTS = [{'c': -10}]                         # −6
OPTIONS = {('max', -6): 1, ('max', -2): 2, ('max', 2): 3, ('min', -2): 4, ('min', 2): 5}


def solve(c=-6):
    return OPTIONS['max', c + 4]


def check(c=-6):
    v = [-(k / 10) ** 2 + 4 * k / 10 + c for k in range(-300, 301)]
    top = max(v)
    kind = 'max' if v[0] < top > v[-1] else 'min'
    return OPTIONS[kind, round(top, 9)]
