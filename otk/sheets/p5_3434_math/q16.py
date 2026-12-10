"""ข้อ 16 — saving 20, 23, 26, … baht over the 31 days of August gives 2,015 baht, 435 short of 2,450 (option 1).

The answer is price − (sum of the savings). ``check`` adds day by day."""

PARAMS = {'price': 2450, 'first': 20, 'step': 3, 'days': 31}
ANSWER = 435
VARIANTS = [{'price': 2500}, {'step': 2}, {'first': 15, 'step': 4, 'days': 30}]


def solve(price=2450, first=20, step=3, days=31):
    return price - (days * first + step * days * (days - 1) // 2)


def check(price=2450, first=20, step=3, days=31):
    s, x = 0, first
    for _ in range(days):
        s, x = s + x, x + step
    return price - s
