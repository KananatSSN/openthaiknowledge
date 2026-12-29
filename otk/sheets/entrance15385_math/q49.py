"""ข้อ 49 — (1) ∫g ≥ 0 and ∫(x − 1) = 2; (2) ∫(x − 1)² = 8/3 exactly.

``check`` adds strips for several g ≥ 0."""
PARAMS = {'one': 2, 'two': (8, 3)}
ANSWER = '(1), (2)'
VARIANTS = [{'one': 3}, {'two': (3, 1)}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(one=2, two=(8, 3)):
    return _label(one <= 2, 3 * two[0] <= 8 * two[1])


def check(one=2, two=(8, 3)):
    n = 400
    xs = [1 + (i + 0.5) * 2 / n for i in range(n)]
    first = second = True
    for g in (lambda x: 0, lambda x: x * x, lambda x: (x - 2) ** 2):
        f = [g(x) + x - 1 for x in xs]
        first = first and sum(f) * 2 / n >= one - 1e-4
        second = second and sum((y - g(x)) ** 2 for x, y in zip(xs, f)) * 2 / n >= two[0] / two[1] - 1e-4
    return _label(first, second)
