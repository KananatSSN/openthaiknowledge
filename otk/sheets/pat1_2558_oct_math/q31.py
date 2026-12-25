"""ข้อ 31 — the group is largest when nobody likes exactly two subjects: 150 + 80 + 60 − 2·30 = 230.

This takes everyone to like at least one subject, which the stem does not say. ``check`` tries every number of students who like
exactly two."""
PARAMS = {'likes': (150, 80, 60), 'three': 30}
ANSWER = 230
VARIANTS = [{'three': 10}, {'likes': (40, 35, 30), 'three': 12}, {'likes': (90, 80, 70), 'three': 50}]


def solve(likes, three):
    return sum(likes) - 2 * three


def check(likes, three):
    m, t, e = (v - three for v in likes)
    best = 0
    for mt in range(min(m, t) + 1):
        for me in range(min(m - mt, e) + 1):
            for te in range(min(t - mt, e - me) + 1):
                best = max(best, three + (m - mt - me) + (t - mt - te) + (e - me - te) + mt + me + te)
    return best
