"""ข้อ 9 — 8 + 9 = 17 < 20 is right (option 2); 15 is not > 18 and 13 ≠ 12.

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (True). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([10, 5], '>', [18]), ([8, 9], '<', [20]), ([7, 6], '=', [12])], 'want': True}
ANSWER = 2
VARIANTS = [{'opts': [([8, 9], '<', [20]), ([10, 5], '>', [18]), ([7, 6], '=', [12])]}, {'opts': [([10, 5], '>', [18]), ([8, 9], '<', [16]), ([7, 6], '=', [13])]}, {'opts': [([10, 9], '>', [18]), ([8, 9], '<', [17]), ([7, 6], '=', [12])]}]


def solve(opts=[([10, 5], '>', [18]), ([8, 9], '<', [20]), ([7, 6], '=', [12])], want=True):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([10, 5], '>', [18]), ([8, 9], '<', [20]), ([7, 6], '=', [12])], want=True):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
