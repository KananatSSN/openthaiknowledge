"""ข้อ 11 — Changes −32, −13, −3, +12, −34: day 7. The answer is the option number.

``check`` looks for the largest fall; n is the value of day 7."""
PARAMS = {'n': 60}
ANSWER = 4
VARIANTS = [{'n': 70}]


def solve(n=60):
    return 4 if 94 - n > 32 else 1


def check(n=60):
    v = {2: 130, 3: 98, 4: 85, 5: 82, 6: 94, 7: n}
    fall = {d: v[d - 1] - v[d] for d in range(3, 8)}
    return (3, 4, 5, 7).index(max(fall, key=fall.get)) + 1

