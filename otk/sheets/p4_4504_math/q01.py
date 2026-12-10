"""ข้อ 1 — 285 ÷ 7 = 40 weeks 5 days (option 1). The answer is the value of that number sentence. It is recorded as (weeks, days). ``check`` counts off 7 days at a time."""

PARAMS = {'days': 285}
ANSWER = (40, 5)
VARIANTS = [{'days': 300}, {'days': 49}, {'days': 1000}]


def solve(days=285):
    return divmod(days, 7)


def check(days=285):
    w, left = 0, days
    while left >= 7:
        left -= 7
        w += 1
    return (w, left)
