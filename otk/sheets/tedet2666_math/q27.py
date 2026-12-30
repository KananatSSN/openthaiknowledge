"""ข้อ 27 — Exchanging a note always adds 1, 4 or 9 notes. The answer is the option number.

``check`` builds the sum note by note; o lists the options."""
PARAMS = {'o': (7, 9, 10, 11, 12)}
ANSWER = 5
VARIANTS = [{'o': (12, 9, 10, 11, 7)}]


def solve(o=(7, 9, 10, 11, 12)):
    made = {a + b + (2700 - 1000 * a - 500 * b) // 100 for a in range(3) for b in range((2700 - 1000 * a) // 500 + 1)}
    wrong = [k for k, x in enumerate(o, 1) if x not in made]
    return wrong[0] if len(wrong) == 1 else None


def check(o=(7, 9, 10, 11, 12)):
    wrong = []
    for k, x in enumerate(o, 1):
        sums = {0}
        for _ in range(x):
            sums = {v + note for v in sums for note in (1000, 500, 100) if v + note <= 2700}
        if 2700 not in sums:
            wrong.append(k)
    return wrong[0] if len(wrong) == 1 else None

