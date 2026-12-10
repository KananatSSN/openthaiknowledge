"""ชุดเสริม ข้อ 1 — 99th from the front and 150th from the back: 99 + 150 − 1 = 248 people (option 2).

The answer is the line's length. ``check`` builds the line."""

PARAMS = {'front': 99, 'back': 150}
ANSWER = 248
VARIANTS = [{'back': 120}, {'front': 50}, {'front': 1, 'back': 1}]


def solve(front=99, back=150):
    return front + back - 1


def check(front=99, back=150):
    return next(n for n in range(1, 10 ** 4) if n - front + 1 == back)
