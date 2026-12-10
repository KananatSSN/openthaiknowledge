"""ข้อ 18 — 42 + 4 = 46 is right (option 3); 33 is not < 29 and 38 is not > 38.

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (True). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([30, 3], '<', [29]), ([29, 9], '>', [38]), ([42, 4], '=', [46])], 'want': True}
ANSWER = 3
VARIANTS = [{'opts': [([42, 4], '=', [46]), ([30, 3], '<', [29]), ([29, 9], '>', [38])]}, {'opts': [([30, 3], '<', [29]), ([29, 9], '>', [37]), ([42, 4], '=', [47])]}, {'opts': [([20, 3], '<', [29]), ([29, 9], '>', [38]), ([42, 4], '=', [45])]}]


def solve(opts=[([30, 3], '<', [29]), ([29, 9], '>', [38]), ([42, 4], '=', [46])], want=True):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([30, 3], '<', [29]), ([29, 9], '>', [38]), ([42, 4], '=', [46])], want=True):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
