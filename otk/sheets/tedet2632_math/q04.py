"""ข้อ 4 — 100 + 900 = 1,000. The answer is the option number.

``check`` lets the balloons compete; o lists the addends."""
PARAMS = {'o': ((300, 600), (400, 500), (50, 850), (200, 700), (100, 900))}
ANSWER = 5
VARIANTS = [{'o': ((300, 600), (400, 500), (50, 850), (400, 700), (100, 900))}]


def solve(o=((300, 600), (400, 500), (50, 850), (200, 700), (100, 900))):
    v = [a + b for a, b in o]
    return v.index(max(v)) + 1


def check(o=((300, 600), (400, 500), (50, 850), (200, 700), (100, 900))):
    return next(k for k, (a, b) in enumerate(o, 1) if all(a - c >= d - b for c, d in o))

