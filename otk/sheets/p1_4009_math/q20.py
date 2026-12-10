"""ข้อ 20 — 100 = 10 + 0 is wrong (option 2); 35 ≠ 36 and 98 > 89 hold.

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (False: the wrong one). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([35, 0], '!=', [36]), ([100], '=', [10, 0]), ([98], '>', [89])], 'want': False}
ANSWER = 2
VARIANTS = [{'opts': [([100], '=', [10, 0]), ([35, 0], '!=', [36]), ([98], '>', [89])]}, {'opts': [([35, 0], '!=', [35]), ([100], '=', [100, 0]), ([98], '>', [89])]}, {'opts': [([35, 0], '!=', [36]), ([100], '=', [100]), ([89], '>', [98])]}]


def solve(opts=[([35, 0], '!=', [36]), ([100], '=', [10, 0]), ([98], '>', [89])], want=False):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([35, 0], '!=', [36]), ([100], '=', [10, 0]), ([98], '>', [89])], want=False):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
