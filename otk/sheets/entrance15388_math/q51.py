"""ข้อ 51 — the income is greatest at (9, 0): source 1 is used up and 1 unit of source 2 is left.

``check`` tries every whole plan."""
PARAMS = {'pay': (300, 400)}
ANSWER = '3'
VARIANTS = [{'pay': (300, 500)}, {'pay': (100, 400)}]


def _pick(x, y):
    left = 18 - 2 * x - 3 * y > 0, 10 - x - 2 * y > 0
    return {(True, True): '1', (True, False): '2', (False, True): '3', (False, False): '4'}[left]


def solve(pay=(300, 400)):
    return _pick(*max(((0, 0), (9, 0), (6, 2), (0, 5)), key=lambda p: p[0] * pay[0] + p[1] * pay[1]))


def check(pay=(300, 400)):
    plans = [(x, y) for x in range(20) for y in range(20) if 2 * x + 3 * y <= 18 and x + 2 * y <= 10]
    return _pick(*max(plans, key=lambda p: p[0] * pay[0] + p[1] * pay[1]))
