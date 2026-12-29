"""ข้อ 11 — 1 < x < 3 puts x² − 4 between −3 and 5. Odd n, x < 1 and x + y < 0 break the others.

``check`` hunts for counterexamples."""
PARAMS = {'b': 5}                               # |x² − 4| < b
ANSWER = '4'
VARIANTS = [{'b': 4}]


def solve(b=5):
    return '4' if b >= 5 else 'ไม่มี'


def check(b=5):
    V = [k / 2 for k in range(-8, 9)]

    def root(t, n):
        return t ** (1 / n) if t >= 0 else -(-t) ** (1 / n)
    t = (all(abs(root(x ** n, n) - abs(x)) < 1e-9 for x in V for n in (2, 3, 4, 5)),
         all(x ** n < x ** (n + 1) for x in V for n in (1, 2, 3) if x > 0),
         all((x * x - y * y) / 2 < x + y for x in V for y in V if x - 1 < y + 1),
         all(abs(x * x - 4) < b for x in (1 + k / 1000 for k in range(1, 2000))))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
