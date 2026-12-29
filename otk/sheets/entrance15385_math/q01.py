"""ข้อ 1 — 50 swim, 30 of them also play football, and 18 of those do no athletics: 12.

``check`` tries the number in all three clubs against the four counts."""
PARAMS = {'all': 80, 'not_swim': 30, 'swim_not_foot': 20, 'foot_swim': 18}
ANSWER = 12
VARIANTS = [{'all': 85}, {'foot_swim': 22}]


def solve(all=80, not_swim=30, swim_not_foot=20, foot_swim=18):
    return all - not_swim - swim_not_foot - foot_swim


def check(all=80, not_swim=30, swim_not_foot=20, foot_swim=18):
    return next(n for n in range(all + 1) if not_swim + swim_not_foot + foot_swim + n == all)
