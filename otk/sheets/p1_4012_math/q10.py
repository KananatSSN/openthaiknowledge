"""ข้อ 10 — 10 + 7 = 17 > 15 = 9 + 6 is right (option 1).

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (True). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([10, 7], '>', [9, 6]), ([4, 4], '=', [8, 4]), ([20, 0], '<', [10, 0])], 'want': True}
ANSWER = 1
VARIANTS = [{'opts': [([4, 4], '=', [8, 4]), ([10, 7], '>', [9, 6]), ([20, 0], '<', [10, 0])]}, {'opts': [([10, 7], '>', [9, 9]), ([4, 4], '=', [8, 0]), ([20, 0], '<', [10, 0])]}, {'opts': [([10, 7], '>', [9, 9]), ([4, 4], '=', [8, 4]), ([10, 0], '<', [20, 0])]}]


def solve(opts=[([10, 7], '>', [9, 6]), ([4, 4], '=', [8, 4]), ([20, 0], '<', [10, 0])], want=True):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([10, 7], '>', [9, 6]), ([4, 4], '=', [8, 4]), ([20, 0], '<', [10, 0])], want=True):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
