"""ข้อ 16 — in 35 the 3 is in the tens place, worth 30 (option 3); in 78 the 8 is in the ones place and in 56 the 5 in the tens place.

Each option is (number, digit, claimed place 0 = ones / 1 = tens, claimed value). The answer is the 1-based correct option. ``check`` reads the digit string."""

PARAMS = {'opts': [(78, 8, 1, 10), (56, 5, 0, 5), (35, 3, 1, 30)]}
ANSWER = 3
VARIANTS = [{'opts': [(78, 8, 0, 8), (56, 5, 0, 5), (35, 3, 0, 3)]}, {'opts': [(78, 8, 1, 80), (56, 5, 1, 50), (35, 3, 1, 3)]}, {'opts': [(35, 3, 1, 30), (78, 8, 1, 10), (56, 5, 0, 5)]}]


def solve(opts=[(78, 8, 1, 10), (56, 5, 0, 5), (35, 3, 1, 30)]):
    ok = []
    for i, (n, d, p, v) in enumerate(opts):
        if n // 10 ** p % 10 == d and d * 10 ** p == v and str(n).count(str(d)) == 1:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None


def check(opts=[(78, 8, 1, 10), (56, 5, 0, 5), (35, 3, 1, 30)]):
    ok = []
    for i, (n, d, p, v) in enumerate(opts):
        s = str(n)[::-1]
        if s.find(str(d)) == p and int(str(d) + "0" * p) == v:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
