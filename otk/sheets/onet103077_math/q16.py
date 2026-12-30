"""ข้อ 16 — In April it falls from 18000 to 16600, by 1400. The answer is the option number.

``check`` computes the changes; a is the value of April."""
PARAMS = {'a': 16600}
ANSWER = 3
VARIANTS = [{'a': 18800}]


def solve(a=16600):
    return 3 if 18000 - a == 1400 else 4 if a - 17900 == 900 else None


def check(a=16600):
    v = [15500, 14300, 18000, a, 17900, 17000]
    d = [y - x for x, y in zip(v, v[1:])]
    return next((k for k, (got, said) in enumerate(zip(d, (1200, 4700, -1400, -900)), 1) if got == said), None)

