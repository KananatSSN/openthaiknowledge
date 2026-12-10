"""ข้อ 9 — the father gave 100 and the mother 40 + 50 = 90, so the father gave 10 baht more (option 2); 2 July had the most spending and 3 July the most income.

The record is a list of (day of July, giver, income, spending). The statements are: the mother gave 10 baht more than the father; the father gave 10 more; 3 July had the most spending; 1 July had the most income. The answer is the 1-based true statement. ``check`` works in satang and ranks the days."""

from fractions import Fraction

PARAMS = {'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)]}
ANSWER = 2
VARIANTS = [{'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75), (1, 'แม่', 20.0, 0)]}, {'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75), (3, '', 0, 30.0), (3, 'แม่', 30.0, 0)]}, {'rows': [(1, 'แม่', 50.0, 0), (1, '', 0, 1.0), (2, 'พ่อ', 50.0, 0), (2, '', 0, 1.0), (3, '', 0, 9.0)]}]


def solve(rows=[(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)]):
    mom = sum(Fraction(str(i)) for _, g, i, _ in rows if g == "แม่")
    dad = sum(Fraction(str(i)) for _, g, i, _ in rows if g == "พ่อ")
    days = sorted({d for d, *_ in rows})
    spend = {d: sum(Fraction(str(s)) for e, _, _, s in rows if e == d) for d in days}
    inc = {d: sum(Fraction(str(i)) for e, _, i, _ in rows if e == d) for d in days}
    claims = [mom - dad == 10, dad - mom == 10,
              all(spend[3] > spend[d] for d in days if d != 3), all(inc[1] > inc[d] for d in days if d != 1)]
    ok = [k + 1 for k, c in enumerate(claims) if c]
    return ok[0] if len(ok) == 1 else None


def check(rows=[(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)]):
    mom = dad = 0
    spend, inc = {}, {}
    for d, g, i, s in rows:
        i, s = round(i * 100), round(s * 100)
        mom += i if g == "แม่" else 0
        dad += i if g == "พ่อ" else 0
        spend[d] = spend.get(d, 0) + s
        inc[d] = inc.get(d, 0) + i
    top_spend = sorted(spend, key=lambda d: -spend[d])
    top_inc = sorted(inc, key=lambda d: -inc[d])
    claims = [mom - dad == 1000, dad - mom == 1000,
              top_spend[0] == 3 and spend[top_spend[0]] > spend[top_spend[1]],
              top_inc[0] == 1 and inc[top_inc[0]] > inc[top_inc[1]]]
    ok = [k + 1 for k, c in enumerate(claims) if c]
    return ok[0] if len(ok) == 1 else None
