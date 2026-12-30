"""ข้อ 28 — 9 + 81 + 72 = 162 numbers below 200, then 201 and 203.

``check`` crosses out the numbers with a repeated digit; n is the place."""
PARAMS = {'n': 164}
ANSWER = 203
VARIANTS = [{'n': 170}]


def solve(n=164):
    place = n - 9 - 81 - 72
    return [200 + 10 * t + u for t in range(10) for u in range(10) if len({2, t, u}) == 3][place - 1]


def check(n=164):
    count = x = 0
    while count < n:
        x += 1
        text = str(x)
        count += all(text.count(c) == 1 for c in text)
    return x

