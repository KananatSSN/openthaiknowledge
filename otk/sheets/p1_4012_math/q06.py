"""ข้อ 6 — 16 = 10 + 6 is the expanded form (option 3).

Each option is (number, tens part, ones part). The answer is the 1-based option that is the number's expanded form (tens value + ones digit). ``check`` reads the digit string."""

PARAMS = {'opts': [(16, 11, 5), (16, 9, 7), (16, 10, 6)]}
ANSWER = 3
VARIANTS = [{'opts': [(16, 10, 6), (16, 11, 5), (16, 9, 7)]}, {'opts': [(17, 11, 6), (17, 10, 7), (17, 9, 8)]}, {'opts': [(19, 10, 8), (19, 10, 9), (19, 9, 10)]}]


def solve(opts=[(16, 11, 5), (16, 9, 7), (16, 10, 6)]):
    ok = [i + 1 for i, (x, t, o) in enumerate(opts) if (t, o) == (x // 10 * 10, x % 10)]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(16, 11, 5), (16, 9, 7), (16, 10, 6)]):
    ok = []
    for i, (x, t, o) in enumerate(opts):
        s = str(x).zfill(2)
        if t == int(s[0] + '0') and o == int(s[1]):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
