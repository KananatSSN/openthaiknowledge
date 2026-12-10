"""ข้อ 10 — 20 = 10 + 0 and 15 = 5 are false; 17 = 10 + 7 is true (option 2).

Each option is (left parts, relation, right parts). The answer is the 1-based true option. ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([20], '=', [10, 0]), ([17], '=', [10, 7]), ([15], '=', [5])]}
ANSWER = 2
VARIANTS = [{'opts': [([20], '=', [10, 10]), ([17], '=', [10, 6]), ([15], '=', [5])]}, {'opts': [([20], '=', [10, 0]), ([17], '=', [10, 6]), ([15], '=', [10, 5])]}, {'opts': [([17], '=', [10, 7]), ([20], '=', [10, 0]), ([15], '=', [5])]}]


def solve(opts=[([20], '=', [10, 0]), ([17], '=', [10, 7]), ([15], '=', [5])]):
    def holds(a, r, b):
        return {"<": a < b, ">": a > b, "=": a == b}[r]
    ok = [i + 1 for i, (a, r, b) in enumerate(opts) if holds(sum(a), r, sum(b))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([20], '=', [10, 0]), ([17], '=', [10, 7]), ([15], '=', [5])]):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        if (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
