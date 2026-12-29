"""ข้อ 20 — The other courses give 34.5 of the 45.5 grade points needed, so mathematics needs 11/3 > 3.5: grade 4, from 80 marks. The key has 81, but the table starts grade 4 at 80.

``check`` tries every mark."""
PARAMS = {'goal': 3.25}
ANSWER = 80
VARIANTS = [{'goal': 3}]
LIMITS = ((4, 80), (3.5, 75), (3, 71), (2.5, 66), (2, 60), (1.5, 54), (1, 49))
OTHERS = ((2, 3), (2, 3.5), (2, 2.5), (2, 3), (3, 3.5))


def solve(goal=3.25):
    need = (goal * 14 - sum(c * g for c, g in OTHERS)) / 3
    return min(low for grade, low in LIMITS if grade >= need)


def check(goal=3.25):
    for score in range(49, 101):
        grade = next(g for g, low in LIMITS if score >= low)
        rows = OTHERS + ((3, grade),)
        if sum(c * g for c, g in rows) / sum(c for c, _ in rows) >= goal:
            return score
