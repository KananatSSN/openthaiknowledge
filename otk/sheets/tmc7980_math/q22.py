"""ข้อ 22 — Neighbouring months agree only for February and March of a common year; the third Friday the 13th is then in November.

``check`` runs through 400 years of the calendar; leap = True keeps only leap years."""
PARAMS = {'leap': False}
ANSWER = (11,)
VARIANTS = [{'leap': True}]


def solve(leap=False):
    days = (31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    shift = [sum(days[:m]) % 7 for m in range(12)]
    third = {c + 1 for m in range(11) if shift[m] == shift[m + 1] for c in range(12) if shift[c] == shift[m] and c not in (m, m + 1)}
    return tuple(sorted(third))


def check(leap=False):
    weekday, third = 0, set()                               # 1 January 2001 was a Monday (0)
    for y in range(2001, 2401):
        is_leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
        friday = []
        for m, d in enumerate((31, 28 + is_leap, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31), 1):
            if (weekday + 12) % 7 == 4:
                friday.append(m)
            weekday = (weekday + d) % 7
        if is_leap == leap:
            for m in friday:
                if m + 1 in friday:
                    third |= set(friday) - {m, m + 1}
    return tuple(sorted(third))
