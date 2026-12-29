"""ข้อ 24 — x² + 2x + 8 > 2x + 24 gives x² > 16, the same as (x − 4)/(x + 4) > 0.

``check`` compares the exponents and the options on quarters."""
PARAMS = {'c': 12}
ANSWER = '3'
VARIANTS = [{'c': 6}]


def solve(c=12):
    return '3' if 2 * c - 8 == 16 else 'ไม่มี'


def check(c=12):
    G = [k / 4 for k in range(-40, 41)]
    opts = (lambda x: x != 0 and 1 / x - 1 / 4 > 0, lambda x: x != 0 and 1 / x + 1 / 4 < 0,
            lambda x: x != -4 and (x - 4) / (x + 4) > 0, lambda x: x * x + 3 * x - 4 < 0)
    return ', '.join(str(i) for i, o in enumerate(opts, 1)
                     if all((0.5 ** (x * x + 2 * x + 8) < 0.25 ** (x + c)) == o(x) for x in G)) or 'ไม่มี'
