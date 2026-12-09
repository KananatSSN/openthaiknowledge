"""ข้อ 3 — week n saves 2n baht a day, 14n a week: week 52 saves 728.

The answer is the week's savings. ``check`` adds the days."""

PARAMS = {'week': 52, 'step': 2}
ANSWER = 728
VARIANTS = [{'week': 30}, {'step': 3}, {'week': 10, 'step': 5}]


def solve(week=52, step=2):
    return 7 * step * week


def check(week=52, step=2):
    return sum(step * week for _ in range(7))
