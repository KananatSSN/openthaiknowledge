"""ข้อ 9 — 19 > 20 and 11 < 11 are false; 6 + 6 = 12 is true (option 3).

Each option is (left parts, relation, right parts). The answer is the 1-based true option. ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([19], '>', [20]), ([11], '<', [11]), ([6, 6], '=', [12])]}
ANSWER = 3
VARIANTS = [{'opts': [([19], '<', [20]), ([11], '<', [11]), ([6, 6], '=', [13])]}, {'opts': [([19], '>', [20]), ([11], '=', [11]), ([6, 5], '=', [12])]}, {'opts': [([6, 6], '=', [12]), ([19], '>', [20]), ([11], '<', [11])]}]


def solve(opts=[([19], '>', [20]), ([11], '<', [11]), ([6, 6], '=', [12])]):
    def holds(a, r, b):
        return {"<": a < b, ">": a > b, "=": a == b}[r]
    ok = [i + 1 for i, (a, r, b) in enumerate(opts) if holds(sum(a), r, sum(b))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([19], '>', [20]), ([11], '<', [11]), ([6, 6], '=', [12])]):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        if (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
