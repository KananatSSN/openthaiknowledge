"""ข้อ 39 — a + b = 25 with a > b makes 3 the mode; the 23rd value is 3 when 8 + a ≥ 23, so a ≥ 15 and b ≤ 10.

``check`` builds the data for every b."""
import statistics

PARAMS = {'n': 45, 'two': 8, 'five': 12}
ANSWER = 10
VARIANTS = [{'n': 51}, {'two': 5}, {'n': 61, 'two': 10, 'five': 14}]


def solve(n=45, two=8, five=12):
    rest, middle = n - two - five, (n + 1) // 2
    a = max(middle - two, rest // 2 + 1, five + 1)
    return rest - a


def check(n=45, two=8, five=12):
    rest, best = n - two - five, None
    for b in range(rest + 1):
        a = rest - b
        data = [2] * two + [3] * a + [4] * b + [5] * five
        if a > b and statistics.multimode(data) == [statistics.median(data)]:
            best = b
    return best
