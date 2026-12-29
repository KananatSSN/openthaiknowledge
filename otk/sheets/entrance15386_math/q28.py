"""ข้อ 28 — the points fall along a straight line, from above 0 on the left: y = a − bx with a, b > 0.

``check`` fits the forms to points read from the figure by least squares."""
# read from the figure, in tenths of its axes: (x, y)
PARAMS = {'pts': ((1, 7), (1.2, 5.8), (2.1, 6.2), (2.1, 5), (3.1, 5.5), (3.1, 4.8), (3.8, 4.4), (4.4, 5), (4.7, 4.1), (5.4, 3.4), (6.1, 3.7),
                  (6.1, 3))}
ANSWER = '2'
VARIANTS = [{'pts': ((1, 2), (2, 2.9), (3, 4.1), (4, 5))}]


def solve(pts=PARAMS['pts']):
    n = len(pts)
    mx, my = sum(x for x, _ in pts) / n, sum(y for _, y in pts) / n
    return '2' if sum((x - mx) * (y - my) for x, y in pts) < 0 else '4'


def check(pts=PARAMS['pts']):
    def fit(g):
        u, v = [g(x) for x, _ in pts], [y for _, y in pts]
        n = len(u)
        mu, mv = sum(u) / n, sum(v) / n
        b = sum((p - mu) * (q - mv) for p, q in zip(u, v)) / sum((p - mu) ** 2 for p in u)
        a = mv - b * mu
        return a, b, sum((q - a - b * p) ** 2 for p, q in zip(u, v))
    (a, b, e), (a2, b2, e2) = fit(lambda x: x), fit(lambda x: x * x)
    score = {'1': sum((y - x + 1) ** 2 for x, y in pts)}
    if a > 0:
        score['2' if b < 0 else '4'] = e
    if a2 > 0 > b2:
        score['3'] = e2
    return min(score, key=score.get)
