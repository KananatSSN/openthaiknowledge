"""ข้อ 20 — 100 − (34 + 27 − 12).

``check`` sorts 100 students into the groups; b is the 12 percent."""
PARAMS = {'b': 12}
ANSWER = 51
VARIANTS = [{'b': 20}]


def solve(b=12):
    return 100 - (34 + 27 - b)


def check(b=12):
    brother = set(range(34))
    sister = set(range(34 - b, 34 - b + 27))
    assert len(brother & sister) == b
    return len(set(range(100)) - brother - sister)

