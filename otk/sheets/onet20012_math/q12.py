"""ข้อ 12 — The number falls 12 times by 0.2%: 7,000(1 − 0.002)¹².

``check`` goes year by year."""

PARAMS = {'people': 7000, 'percent': 0.2, 'start': 2571, 'end': 2583}
ANSWER = 7000 * (1 - 0.002) ** 12
VARIANTS = [{'people': 5000}, {'percent': 1.5}, {'end': 2575}]


def solve(people=7000, percent=0.2, start=2571, end=2583):
    return people * (1 - percent / 100) ** (end - start)


def check(people=7000, percent=0.2, start=2571, end=2583):
    for _ in range(start, end):
        people -= people * percent / 100
    return people
