"""ข้อ 22 — 13 March 2020 is a Friday; 13 September 2019 lies 182 = 26 · 7 days before it (13 December 2019 is a Friday too, but no option).

``check`` uses a formula for the weekday; year is the 2019 and options the numbers of the months."""
PARAMS = {'year': 2019, 'options': (6, 7, 8, 9, 10)}
ANSWER = (9,)
VARIANTS = [{'year': 2019, 'options': (11, 12)}]


def solve(year=2019, options=(6, 7, 8, 9, 10)):
    # go back from 13 March 2020
    out, back, month, y = [], 0, 3, 2020
    while y > year or month > 1:
        month -= 1
        if month == 0:
            month, y = 12, y - 1
        back += 28 + (y % 4 == 0) if month == 2 else 30 if month in (4, 6, 9, 11) else 31
        if y == year and back % 7 == 0 and month in options:
            out.append(month)
    return tuple(sorted(out))


def check(year=2019, options=(6, 7, 8, 9, 10)):
    def weekday(y, m, d):                                   # Sakamoto's method, 0 = Sunday
        y -= m < 3
        return (y + y // 4 - y // 100 + y // 400 + (0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4)[m - 1] + d) % 7
    assert weekday(2020, 3, 13) == 5
    return tuple(m for m in options if weekday(year, m, 13) == 5)

