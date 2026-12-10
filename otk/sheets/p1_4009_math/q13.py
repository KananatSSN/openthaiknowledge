"""ข้อ 13 — 45 = 40 + 5 is the expanded form (option 3); 32 ≠ 30 + 5 and 61 ≠ 60 + 0.

Each option is (number, tens part, ones part). The answer is the 1-based option that is the number's expanded form (tens value + ones digit). ``check`` reads the digit string."""

PARAMS = {'opts': [(32, 30, 5), (61, 60, 0), (45, 40, 5)]}
ANSWER = 3
VARIANTS = [{'opts': [(45, 40, 5), (32, 30, 5), (61, 60, 0)]}, {'opts': [(32, 30, 2), (61, 60, 0), (45, 40, 4)]}, {'opts': [(32, 30, 5), (61, 60, 1), (45, 50, 5)]}]


def solve(opts=[(32, 30, 5), (61, 60, 0), (45, 40, 5)]):
    ok = [i + 1 for i, (x, t, o) in enumerate(opts) if (t, o) == (x // 10 * 10, x % 10)]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(32, 30, 5), (61, 60, 0), (45, 40, 5)]):
    ok = []
    for i, (x, t, o) in enumerate(opts):
        s = str(x).zfill(2)
        if t == int(s[0] + '0') and o == int(s[1]):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
