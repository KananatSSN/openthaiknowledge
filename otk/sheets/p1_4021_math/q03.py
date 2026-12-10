"""ข้อ 3 — 5 ≠ 5 is false (option 2); 3 < 4 and 9 > 8 hold.

Each option is (left parts, relation, right parts) with relation "=", "!=", "<" or ">". The answer is the 1-based option whose truth is `want` (False: the wrong one). ``check`` looks at the sign of left − right."""

PARAMS = {'opts': [([3], '<', [4]), ([5], '!=', [5]), ([9], '>', [8])], 'want': False}
ANSWER = 2
VARIANTS = [{'opts': [([5], '!=', [5]), ([3], '<', [4]), ([9], '>', [8])]}, {'opts': [([3], '<', [2]), ([5], '!=', [6]), ([9], '>', [8])]}, {'opts': [([3], '<', [4]), ([5], '!=', [4]), ([8], '>', [9])]}]


def solve(opts=[([3], '<', [4]), ([5], '!=', [5]), ([9], '>', [8])], want=False):
    res = [{"<": sum(a) < sum(b), ">": sum(a) > sum(b), "=": sum(a) == sum(b), "!=": sum(a) != sum(b)}[r] for a, r, b in opts]
    ok = [i + 1 for i, x in enumerate(res) if x == want]
    return ok[0] if len(ok) == 1 else None


def check(opts=[([3], '<', [4]), ([5], '!=', [5]), ([9], '>', [8])], want=False):
    ok = []
    for i, (a, r, b) in enumerate(opts):
        d = sum(a) - sum(b)
        holds = (r == "<" and d < 0) or (r == ">" and d > 0) or (r == "=" and d == 0) or (r == "!=" and d != 0)
        if holds == want:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
