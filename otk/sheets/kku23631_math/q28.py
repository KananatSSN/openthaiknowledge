"""ข้อ 28 — box plot 25, 45, 55, 80, 95 with a pass mark of 50: the range is 70, not 35; the mean is not shown; 25-55 spans 30, less than
55-95's 40; the median 55 is above 50, so more than half pass (option 4).

The answer is the true option. ``solve`` reads the five numbers; ``check`` builds a class of 101 scores with that summary and counts.
"""

PARAMS = {"summary": (25, 45, 55, 80, 95), "pass_mark": 50}
ANSWER = 4
VARIANTS = [{"summary": (25, 40, 60, 70, 90)}, {"pass_mark": 40}, {"summary": (30, 50, 52, 85, 99), "pass_mark": 45}]


def _pick(rng, lower_wider, more_pass):
    claims = {1: rng == 35, 2: False, 3: lower_wider, 4: more_pass}
    hits = [o for o, v in claims.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(summary=(25, 45, 55, 80, 95), pass_mark=50):
    lo, q1, med, q3, hi = summary
    return _pick(hi - lo, med - lo > hi - med, med > pass_mark)


def check(summary=(25, 45, 55, 80, 95), pass_mark=50):
    lo, q1, med, q3, hi = summary
    scores = []
    for (a, b) in ((lo, q1), (q1, med), (med, q3), (q3, hi)):
        scores += [a + (b - a) * i / 25 for i in range(25)]
    scores = sorted(scores + [hi])
    passed = sum(1 for s in scores if s >= pass_mark)
    half = scores[: len(scores) // 2 + 1]
    upper = scores[len(scores) // 2:]
    return _pick(max(scores) - min(scores), max(half) - min(half) > max(upper) - min(upper), passed > len(scores) - passed)
