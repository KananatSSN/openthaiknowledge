"""ข้อ 17 — 40 + 4 = 44, so 40 + 4 < 44 is the wrong sign (option 3).

Each option is (left parts, relation, right parts). The answer is the 1-based option whose truth is `want` (False here: the wrong one). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([40, 4], '=', [44]), ([40, 4], '>', [40]), ([40, 4], '<', [44])], 'want': False}
ANSWER = 3
VARIANTS = [{'opts': [([40, 4], '=', [45]), ([40, 4], '>', [40]), ([40, 4], '<', [45])]}, {'opts': [([30, 4], '=', [34]), ([30, 4], '<', [30]), ([30, 4], '<', [35])]}, {'opts': [([40, 4], '<', [44]), ([40, 4], '=', [44]), ([40, 4], '>', [40])]}]


def solve(opts=[([40, 4], '=', [44]), ([40, 4], '>', [40]), ([40, 4], '<', [44])], want=False):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([40, 4], '=', [44]), ([40, 4], '>', [40]), ([40, 4], '<', [44])], want=False):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
