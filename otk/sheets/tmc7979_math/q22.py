"""ข้อ 22 — Only February and March of a common year agree, so the third month is April, 31 days later: Monday.

``check`` runs through 400 years of the calendar; third is how many months after the first the asked month is."""
PARAMS = {'third': 2}
ANSWER = ('จันทร์',)
VARIANTS = [{'third': 3}]
DAYS = ('จันทร์', 'อังคาร', 'พุธ', 'พฤหัสบดี', 'ศุกร์', 'เสาร์', 'อาทิตย์')


def solve(third=2):
    out = set()
    for february in (28, 29):
        days = (31, february, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
        for m in range(12 - third):
            if days[m] % 7 == 0:
                out.add(DAYS[(4 + sum(days[m:m + third])) % 7])
    return tuple(sorted(out))


def check(third=2):
    weekday, out = 0, set()                                 # 1 January 2001 was a Monday (0)
    for y in range(2001, 2401):
        leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
        thirteenth = []
        for d in (31, 28 + leap, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31):
            thirteenth.append((weekday + 12) % 7)
            weekday = (weekday + d) % 7
        for m in range(12 - third):
            if thirteenth[m] == thirteenth[m + 1] == 4:
                out.add(DAYS[thirteenth[m + third]])
    return tuple(sorted(out))

