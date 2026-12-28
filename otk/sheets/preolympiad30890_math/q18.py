"""ข้อ 18 — If all 300 were children: 15,000 baht; the extra 3,750 means 75 adults, so 225 − 75 = 150.

``check`` tries each number of adults."""

PARAMS = {'people': 300, 'money': 18_750}
ANSWER = 150
VARIANTS = [{'money': 20_000}, {'people': 200, 'money': 12_500}, {'people': 90, 'money': 5000}]


def solve(people=300, money=18_750):
    adults = (money - 50 * people) // 50
    return people - 2 * adults


def check(people=300, money=18_750):
    return next(people - a - a for a in range(people + 1) if 100 * a + 50 * (people - a) == money)
