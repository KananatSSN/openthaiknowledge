"""ข้อ 46 — 85% of 40 students, that is 34, have lower marks.

``check`` counts in a list of 40 places."""
PARAMS = {'below': 34}                          # the number in statement 4
ANSWER = '4'
VARIANTS = [{'below': 30}]


def solve(below=34):
    return '4' if below == 0.85 * 40 else 'ไม่มี'


def check(below=34):
    place = next(k for k in range(41) if 100 * k >= 85 * 40)       # so many are below
    t = (False, place == 85, False, place == below, 40 - place - 1 == 15)     # 1 and 3 speak of the mark, not of the place
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
