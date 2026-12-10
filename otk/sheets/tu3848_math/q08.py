"""ข้อ 8 — the roots 3 ± a are symmetric about x = 3, so the vertex is (3, 37) and 4pq = 444.

The answer is 4pq. ``check`` builds the parabola for a = 5 and samples it."""

PARAMS = {'mid': 3, 'top': 37}
ANSWER = 444
VARIANTS = [{'mid': 5}, {'top': 20}, {'mid': -2, 'top': 10}]
TOL = 1e-3


def solve(mid=3, top=37):
    return 4 * mid * top


def check(mid=3, top=37):
    a = 5.0
    k = top / (a * a)
    f = lambda x: -k * (x - mid + a) * (x - mid - a)
    xs = [mid - a + i * 2 * a / 200000 for i in range(200001)]
    p = max(xs, key=f)
    v = 4 * p * f(p)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
