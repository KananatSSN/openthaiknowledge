"""ข้อ 14 — x² − 2x + 2 = (x − 1)² + 1 is never negative; the other three hold on [0, 1].

``check`` samples the universe."""
PARAMS = {'ask': False}
ANSWER = '4'
VARIANTS = [{'ask': True}]


def solve(ask=False):
    least = 2 - 1
    return ', '.join(str(i) for i, v in enumerate((True, True, 1 > 1 / 2, least < 0), 1) if v == ask)


def check(ask=False):
    xs = [k / 200 for k in range(201)]
    truth = (any(x * x == x for x in xs), all(x * x <= x for x in xs), any(x > 0.5 and x * x > 0.5 for x in xs),
             all(x * x - 2 * x + 2 < 0 for x in xs))
    return ', '.join(str(i) for i, v in enumerate(truth, 1) if v == ask)
