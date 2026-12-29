"""ข้อ 27 — For x > 2 it is x − 1 + 3x − 6 < 17, so x < 6; the interval is (2, 6) and a + b = 8.

``check`` scans x in steps of 1/100."""
PARAMS = {'bound': 17, 'start': 2}
ANSWER = 8
VARIANTS = [{'bound': 21}, {'start': 3}]


def solve(bound=17, start=2):
    return start + (bound + 7) / 4      # start ≥ 2, where both bars open with a plus sign


def check(bound=17, start=2):
    good = [k for k in range(-2000, 2001) if abs(k - 100) + abs(600 - 3 * k) < 100 * bound and k > 100 * start]
    assert len(good) == good[-1] - good[0] + 1
    return (good[0] - 1 + good[-1] + 1) / 100
