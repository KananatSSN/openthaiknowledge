"""ข้อ 24 — y = 3f(x/2) + 5 gives x = 2f⁻¹((y − 5)/3).

``check`` tests the options on several functions; k is the number of the 2 in g(2x)."""
PARAMS = {'k': 2}
ANSWER = '2f⁻¹((x − 5)/3)'
VARIANTS = [{'k': 1}]


def solve(k=2):
    return '2f⁻¹((x − 5)/3)' if k == 2 else 'ไม่มี'


def check(k=2):
    names = None
    for f, inv in ((lambda x: 2 * x + 7, lambda y: (y - 7) / 2), (lambda x: x ** 3 if x >= 0 else -((-x) ** 3),
                                                                   lambda y: y ** (1 / 3) if y >= 0 else -((-y) ** (1 / 3)))):
        def g(x, f=f):
            return 3 * f(x / k) + 5
        options = {'(3f⁻¹(x) + 5)/2': lambda x, i=inv: (3 * i(x) + 5) / 2, '3f⁻¹(x/2) + 5': lambda x, i=inv: 3 * i(x / 2) + 5,
                   '2/(3f⁻¹(x) + 5)': lambda x, i=inv: 2 / (3 * i(x) + 5), '(1/3)f⁻¹(x/2) − 5': lambda x, i=inv: i(x / 2) / 3 - 5,
                   '2f⁻¹((x − 5)/3)': lambda x, i=inv: 2 * i((x - 5) / 3)}
        good = {n for n, h in options.items() if all(abs(h(g(x)) - x) < 1e-6 for x in (0.7, 1.9, 5, -3.3))}
        names = good if names is None else names & good
    return ', '.join(names) or 'ไม่มี'
