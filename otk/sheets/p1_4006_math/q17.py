"""ข้อ 17 — 40 + 6 = 46, so 48 < 40 + 6 is wrong (option 3); 98 = 90 + 8 and 54 > 52 hold.

Each option is (left parts, relation, right parts). The answer is the 1-based option whose truth is `want` (False: the wrong one). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([98], '=', [90, 8]), ([54], '>', [50, 2]), ([48], '<', [40, 6])], 'want': False}
ANSWER = 3
VARIANTS = [{'opts': [([98], '=', [90, 7]), ([54], '>', [50, 2]), ([48], '<', [40, 9])]}, {'opts': [([98], '=', [90, 8]), ([54], '>', [50, 6]), ([48], '>', [40, 6])]}, {'opts': [([48], '<', [40, 6]), ([98], '=', [90, 8]), ([54], '>', [50, 2])]}]


def solve(opts=[([98], '=', [90, 8]), ([54], '>', [50, 2]), ([48], '<', [40, 6])], want=False):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([98], '=', [90, 8]), ([54], '>', [50, 2]), ([48], '<', [40, 6])], want=False):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
