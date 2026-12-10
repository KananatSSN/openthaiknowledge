"""ข้อ 3 — 3 + 4 = 7 ≠ 9 and 2 + 2 = 4 ≠ 6, but 4 + 3 = 7 > 6 = 5 + 1 (option 3).

Each option is (left parts, relation, right parts). The answer is the 1-based true option. ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([3, 4], '=', [6, 3]), ([2, 2], '=', [3, 3]), ([4, 3], '>', [5, 1])]}
ANSWER = 3
VARIANTS = [{'opts': [([3, 4], '=', [4, 3]), ([2, 2], '=', [3, 3]), ([4, 3], '>', [5, 2])]}, {'opts': [([3, 4], '=', [6, 3]), ([2, 2], '<', [3, 3]), ([4, 3], '>', [5, 3])]}, {'opts': [([4, 3], '>', [5, 1]), ([3, 4], '=', [6, 3]), ([2, 2], '=', [3, 3])]}]


def solve(opts=[([3, 4], '=', [6, 3]), ([2, 2], '=', [3, 3]), ([4, 3], '>', [5, 1])]):
    ok = [i + 1 for i, (a, r, b) in enumerate(opts) if {"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b)}[r]]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([3, 4], '=', [6, 3]), ([2, 2], '=', [3, 3]), ([4, 3], '>', [5, 1])]):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        if (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
