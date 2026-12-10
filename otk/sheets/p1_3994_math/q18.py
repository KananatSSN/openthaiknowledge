"""ข้อ 18 — 36 ≠ 63, 36 is not > 60, but 36 < 63 (option 3).

Each option is (left parts, relation, right parts). The answer is the 1-based option whose truth is `want` (True here). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([36], '=', [60, 3]), ([36], '>', [60]), ([36], '<', [63])], 'want': True}
ANSWER = 3
VARIANTS = [{'opts': [([36], '=', [30, 6]), ([36], '>', [60]), ([36], '<', [30])]}, {'opts': [([36], '=', [60, 3]), ([36], '<', [60]), ([63], '<', [36])]}, {'opts': [([36], '<', [63]), ([36], '=', [60, 3]), ([36], '>', [60])]}]


def solve(opts=[([36], '=', [60, 3]), ([36], '>', [60]), ([36], '<', [63])], want=True):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([36], '=', [60, 3]), ([36], '>', [60]), ([36], '<', [63])], want=True):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
