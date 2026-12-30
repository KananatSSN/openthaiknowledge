"""ข้อ 2 — The mirror keeps each hand at its number: the long one at 3, the short one just past 2. The answer is the option number.

``check`` draws the hands of each option; o lists hour and minute."""
PARAMS = {'o': [[2, 3], [2, 15], [2, 30], [3, 10], [3, 15]]}
ANSWER = 2
VARIANTS = [{'o': [[2, 15], [2, 30], [3, 10], [3, 15], [2, 3]]}]


def solve(o=[[2, 3], [2, 15], [2, 30], [3, 10], [3, 15]]):
    return o.index([2, 3 * 5]) + 1


def check(o=[[2, 3], [2, 15], [2, 30], [3, 10], [3, 15]]):
    fits = [k for k, (h, m) in enumerate(o, 1) if 6 * m == 90 and 60 < 30 * h + m / 2 < 90]
    return fits[0] if len(fits) == 1 else None

