"""ข้อ 59 — Σz² = n = 5; the middle three add to 393 of 655, so x + (x + 40) = 262 and x = 111.

``check`` tries every least value and tests the finished data."""
PARAMS = {'span': 40}
ANSWER = 111
VARIANTS = [{'span': 30}]


def solve(span=40):
    return (5 * 131 - 3 * 131 - span) / 2


def check(span=40):
    hits = []
    for x in range(131):
        data = [x, 121, 131, 141, x + span]
        if sum(data) == 5 * 131:
            mean = sum(data) / 5
            var = sum((v - mean) ** 2 for v in data) / 5
            assert abs(sum((v - mean) ** 2 / var for v in data) - 5) < 1e-9
            hits.append(x)
    assert len(hits) == 1
    return hits[0]
