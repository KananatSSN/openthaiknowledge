"""ข้อ 5 — 25, 21, 12, 15, 25, 21, 12, 15 repeats a block (option 4); the others count steadily.

The answer is the 1-based option that repeats a block of numbers. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[78, 74, 70, 66, 62, 58, 54], [62, 59, 56, 53, 50, 47, 44], [45, 48, 51, 54, 57, 60, 63], [25, 21, 12, 15, 25, 21, 12, 15]]}
ANSWER = 4
VARIANTS = [{'opts': [[25, 21, 12, 15, 25, 21, 12, 15], [62, 59, 56, 53, 50, 47, 44], [45, 48, 51, 54, 57, 60, 63], [78, 74, 70, 66, 62, 58, 54]]}, {'opts': [[78, 74, 70, 66, 62, 58, 54], [3, 1, 3, 1, 3, 1, 3], [45, 48, 51, 54, 57, 60, 63], [25, 21, 12, 15, 26, 21, 12, 15]]}, {'opts': [[78, 74, 70, 66, 62, 58, 54], [62, 59, 56, 53, 50, 47, 44], [7, 8, 9, 7, 8, 9, 7], [25, 21, 12, 15, 25, 20, 12, 15]]}]


def solve(opts=[[78, 74, 70, 66, 62, 58, 54], [62, 59, 56, 53, 50, 47, 44], [45, 48, 51, 54, 57, 60, 63], [25, 21, 12, 15, 25, 21, 12, 15]]):
    ok = [i + 1 for i, s in enumerate(opts) if any(all(s[j] == s[j % p] for j in range(len(s))) for p in range(1, len(s) // 2 + 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[78, 74, 70, 66, 62, 58, 54], [62, 59, 56, 53, 50, 47, 44], [45, 48, 51, 54, 57, 60, 63], [25, 21, 12, 15, 25, 21, 12, 15]]):
    ok = []
    for i, s in enumerate(opts):
        if min((p for p in range(1, len(s) + 1) if s[p:] == s[:len(s) - p]), default=len(s)) <= len(s) // 2:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
