"""ข้อ 7 — f(1) = 1 and f′(1) = 0 give a = b = ½. f′ goes from + to − at x = −1 (ก); (f ∘ f)(x) → f(1) = 1 and
2a² + 2b² = 1 (ข): both are right.

The tangent at (1, 1) has slope ``m`` (0 as printed) and ก names the point ``at``. ``check`` compares values of f near those
points."""
PARAMS = {'m': 0, 'at': -1}
ANSWER = 'กข'
VARIANTS = [{'at': 1}, {'m': 0.5}, {'m': 2, 'at': 1}]


def solve(m, at):
    # a = (1 + m)/2 and b = (1 − m)/2; 2a² + 2b² = 1 + m² and f(1 + m²) = 1 only for m = 0
    return ('ก' if m == 0 and at == -1 else '') + ('ข' if m == 0 else '') or 'ไม่มี'


def check(m, at):
    # a + b = 1 and a − b = m
    a = next(k / 100 for k in range(-1000, 1001) if abs(k / 100 - (1 - k / 100) - m) < 1e-9)
    b = 1 - a
    f = lambda x: a * x + b / x
    h = 1e-3
    first = f(at) > f(at - h) and f(at) > f(at + h)
    near = (f(f(1 + 1e-6)) + f(f(1 - 1e-6))) / 2
    second = abs(near - f(2 * a * a + 2 * b * b)) < 1e-6
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
