"""ข้อ 10 — 85 = 3 + 10 + 17 + 24 + 31, so both months have 31 days: July and August. The third is September, where Monday is the 3rd, 10th,
17th and 24th: 54.

``check`` runs through 28 years; s is the 85 and days are the weekdays (0 = Monday)."""
PARAMS = {'s': 85, 'days': (1, 4, 0)}
ANSWER = (54,)
VARIANTS = [{'s': 85, 'days': (1, 4, 6)}]


def solve(s=85, days=(1, 4, 0)):
    # the first month has the days 3, 10, … of the asked weekday; 1 August is two days after the same weekday
    first = (s - 70) // 5
    assert (days[0] + 31) % 7 == days[1]
    third = (days[1] + 31) % 7                              # the weekday of the 3rd day of September
    start = (first + days[2] - third) % 7 or 7
    return (sum(range(start, 31, 7)),)


def check(s=85, days=(1, 4, 0)):
    w, out = 0, set()                                       # 1 January 2001 was a Monday
    for y in range(2001, 2029):
        months = []
        for d in (31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31):
            months.append([sum(t for t in range(1, d + 1) if (w + t - 1) % 7 == k) for k in range(7)])
            w = (w + d) % 7
        for k in range(10):
            if months[k][days[0]] == months[k + 1][days[1]] == s:
                out.add(months[k + 2][days[2]])
    return tuple(sorted(out))

