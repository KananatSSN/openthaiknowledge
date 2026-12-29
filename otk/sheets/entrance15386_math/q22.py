"""ข้อ 22 — 1/(√(4 + x) + 2) → ¼, whatever f(0) is.

``check`` compares values close to 0."""
PARAMS = {'c': 4}
ANSWER = '1'
VARIANTS = [{'c': 0.25}]


def solve(c=4):
    v = 1 / (2 * c ** 0.5)
    return {0.25: '1', 1.0: '2'}[v]


def check(c=4):
    def f(x):
        return ((c + x) ** 0.5 - c ** 0.5) / x
    left, right = f(-1e-6), f(1e-6)
    both = abs(left - right) < 1e-3
    return ', '.join(str(i) for i, t in enumerate((both and abs(left - 0.25) < 1e-3, both and abs(left - 1) < 1e-3, False, not both), 1) if t)
