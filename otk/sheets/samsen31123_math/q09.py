"""ข้อ 9 — 90, 180, 360, … add to 90(2ⁿ − 1); 7 days give 11430 and 8 days 22950 ≥ 18900, so day 8 counting 25 Dec: 1 Jan 2568
(option 3).

The answer is the option. ``opts`` are the choices as day numbers (25 Dec = day 1). ``check`` saves day by day."""

PARAMS = {'price': 18900, 'first': 90, 'opts': (6, 7, 8, 9)}
ANSWER = 3
VARIANTS = [{'price': 30000}, {'first': 60}, {'price': 6000}]


def solve(price=18900, first=90, opts=(6, 7, 8, 9)):
    n = 1
    while first * (2 ** n - 1) < price:
        n += 1
    return opts.index(n) + 1 if n in opts else None


def check(price=18900, first=90, opts=(6, 7, 8, 9)):
    total, day, amt = 0, 0, first
    while total < price:
        day += 1
        total += amt
        amt *= 2
    return opts.index(day) + 1 if day in opts else None
