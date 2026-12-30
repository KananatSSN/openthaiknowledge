"""ข้อ 11 — 75 years of 365 days less 196 days are 27,179 days.

``check`` counts the days to the end of the year and from its beginning; d is the day in April."""
PARAMS = {'d': 11}
ANSWER = 717
VARIANTS = [{'d': 21}]


def solve(d=11):
    back = (30 - d) + 31 + 30 + 31 + 31 + 30 + 24
    n = 75 * 365 - back
    return (n - 20009) // 10 if n % 10 == 9 else None


def check(d=11):
    length = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    n = 0
    year, month, day = 2538, 10, 24
    n += length[month - 1] - day + sum(length[month:])
    n += sum(sum(length) for _ in range(year + 1, 2613))
    n += sum(length[:3]) + d
    text = str(n)
    return int(text[1:4]) if text[0] == '2' and text[4] == '9' else None

