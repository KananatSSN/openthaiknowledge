"""ข้อ 47 — b = 6 and c = 12, so f′ = 3(x + 2)² is never below 0.

``check`` compares values of f."""
PARAMS = {'d': 6}                               # f″(−1)
ANSWER = '1'
VARIANTS = [{'d': 0}, {'d': 12}]


def solve(d=6):
    other = -2 * (d + 6) / 6 + 2                # the critical numbers add to −2b/3
    return '1' if other == -2 else '3' if other > -2 else 'ไม่มี'


def check(d=6):
    b = next(k / 2 for k in range(-60, 61) if 6 * -1 + k == d)
    c = next(k / 2 for k in range(-400, 400) if 12 - 4 * b + k / 2 == 0)

    def f(x):
        return x ** 3 + b * x * x + c * x
    v = [f(k / 16) for k in range(-160, 161)]
    near = [k / 100 for k in range(-10, 11) if k]
    truth = (all(p < q for p, q in zip(v, v[1:])), all(p > q for p, q in zip(v, v[1:])),
             all(f(-2 + h) < f(-2) for h in near), all(f(-1 + h) > f(-1) for h in near))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
