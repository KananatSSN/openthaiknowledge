"""ข้อ 9 — x < −1 or 1 < x < 5; |2x − 1| > 1 is x < 0 or x > 1, which holds all of it.

``check`` tests tenths."""
PARAMS = {'r': 5}                               # (x + 1)(x − r)/(x − 1)
ANSWER = '2'
VARIANTS = [{'r': 4}]


def solve(r=5):
    return '2' if r > 4 else '2, 4'


def check(r=5):
    G = [k / 10 for k in range(-200, 201)]
    A = [x for x in G if x != 1 and (x + 1) * (x - r) / (x - 1) < 0]
    t = (lambda x: x * x - 6 * x + 5 > 0, lambda x: abs(2 * x - 1) > 1, lambda x: 1 < abs(x) < 2,
         lambda x: x < -1 or 1 < x < 4, lambda x: x * x - 1 < 0)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if all(f(x) for x in A))
