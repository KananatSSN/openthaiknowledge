"""ข้อ 18 — 58 ≠ 85, 31 is not > 37, but 49 ≠ 45 is true (option 2).

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (True). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([50, 8], '=', [80, 5]), ([49], '!=', [40, 5]), ([30, 1], '>', [37])], 'want': True}
ANSWER = 2
VARIANTS = [{'opts': [([50, 8], '=', [50, 8]), ([49], '!=', [40, 9]), ([30, 1], '>', [37])]}, {'opts': [([50, 8], '=', [80, 5]), ([49], '!=', [40, 9]), ([30, 9], '>', [37])]}, {'opts': [([49], '!=', [40, 5]), ([50, 8], '=', [80, 5]), ([30, 1], '>', [37])]}]


def solve(opts=[([50, 8], '=', [80, 5]), ([49], '!=', [40, 5]), ([30, 1], '>', [37])], want=True):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([50, 8], '=', [80, 5]), ([49], '!=', [40, 5]), ([30, 1], '>', [37])], want=True):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
