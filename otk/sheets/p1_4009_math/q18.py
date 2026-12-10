"""ข้อ 18 — 40 < 81 is right (option 1); 66 ≠ 60 and 28 is not > 39.

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (True). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([40], '<', [80, 1]), ([66], '=', [60]), ([28], '>', [39])], 'want': True}
ANSWER = 1
VARIANTS = [{'opts': [([66], '=', [60]), ([40], '<', [80, 1]), ([28], '>', [39])]}, {'opts': [([40], '>', [80, 1]), ([66], '=', [66]), ([28], '>', [39])]}, {'opts': [([40], '>', [80, 1]), ([66], '=', [60]), ([48], '>', [39])]}]


def solve(opts=[([40], '<', [80, 1]), ([66], '=', [60]), ([28], '>', [39])], want=True):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([40], '<', [80, 1]), ([66], '=', [60]), ([28], '>', [39])], want=True):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
