"""ข้อ 23 — The terms are −n, 2·2⁻ⁿ, n² and 2ⁿ; only the second kind adds up.

``check`` looks at terms far out."""
PARAMS = {'base': 2}                            # base^(−x) for x ≥ 0
ANSWER = '2'
VARIANTS = [{'base': 0.5}]


def solve(base=2):
    return '2' if base > 1 else '4'


def check(base=2):
    def f(x):
        return base ** -x if x >= 0 else x
    opts = (lambda n: f(f(-n)), lambda n: 2 * f(n), lambda n: f(-n) ** 2, lambda n: 1 / f(n))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if sum(abs(o(n)) for n in range(60, 120)) < 1e-9)
