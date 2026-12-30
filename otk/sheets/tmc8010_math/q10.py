"""ข้อ 10 — Two months with 31 days follow each other inside a year only in July and August, so the fourth month is October.

``check`` runs through 28 years; the weekdays (0 = Monday) are the parameter."""
PARAMS = {'days': (0, 3, 6)}
ANSWER = (10,)
VARIANTS = [{'days': (0, 3, 3)}]


def solve(days=(0, 3, 6)):
    a, b = (days[1] - days[0]) % 7, (days[2] - days[1]) % 7
    out = set()
    for feb in (28, 29):
        m = (31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
        out |= {k + 4 for k in range(9) if m[k] % 7 == a and m[k + 1] % 7 == b}
    return tuple(sorted(out))


def check(days=(0, 3, 6)):
    w, out = 0, set()                                       # 1 January 2001 was a Monday
    for y in range(2001, 2029):
        first = []
        for d in (31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31):
            first.append(w)
            w = (w + d) % 7
        out |= {k + 4 for k in range(9) if tuple(first[k:k + 3]) == days}
    return tuple(sorted(out))
