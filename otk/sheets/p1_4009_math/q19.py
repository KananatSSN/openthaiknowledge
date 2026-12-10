"""ข้อ 19 — 20 + 0 = 20 is right (option 2); 15 ≠ 20 and 55 is not < 55.

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (True). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([10, 5], '=', [15, 5]), ([20, 0], '=', [20]), ([50, 5], '<', [55])], 'want': True}
ANSWER = 2
VARIANTS = [{'opts': [([20, 0], '=', [20]), ([10, 5], '=', [15, 5]), ([50, 5], '<', [55])]}, {'opts': [([10, 5], '=', [15, 0]), ([20, 0], '=', [21]), ([50, 5], '<', [55])]}, {'opts': [([10, 5], '=', [15, 5]), ([20, 0], '=', [2]), ([50, 5], '<', [56])]}]


def solve(opts=[([10, 5], '=', [15, 5]), ([20, 0], '=', [20]), ([50, 5], '<', [55])], want=True):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([10, 5], '=', [15, 5]), ([20, 0], '=', [20]), ([50, 5], '<', [55])], want=True):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
