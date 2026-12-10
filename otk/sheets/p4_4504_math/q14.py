"""ข้อ 14 — (583 + 600 + 650) ÷ 3 = 611 cakes a day (option 2). The answer is the value of that number sentence. ``check`` adds the days one at a time."""

PARAMS = {'xs': [583, 600, 650]}
ANSWER = 611
VARIANTS = [{'xs': [583, 601, 650]}, {'xs': [500, 520, 540]}, {'xs': [12, 30, 45]}]


def solve(xs=[583, 600, 650]):
    q, r = divmod(sum(xs), len(xs))
    return q if r == 0 else sum(xs) / len(xs)


def check(xs=[583, 600, 650]):
    t = 0
    for x in xs:
        t += x
    return t // len(xs) if t % len(xs) == 0 else t / len(xs)
