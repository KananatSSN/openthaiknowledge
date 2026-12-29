"""ข้อ 15 — Half of the class, the 25 who failed, are below this student, who therefore has 60 or more.

``check`` places the student in sets of marks that fit."""
PARAMS = {'failed': 25}
ANSWER = '1'
VARIANTS = [{'failed': 30}]


def solve(failed=25):
    return '1' if failed <= 25 else '2'


def check(failed=25):
    S = set()
    for low in (range(10, 60), [59] * 50):
        for high in (range(60, 100), range(70, 100)):
            x = sorted(list(low)[:failed]) + sorted(list(high)[:50 - failed])
            S.add(x[25])                        # 25 marks, that is 50%, stand before it
    t = (all(v >= 60 for v in S), all(v <= 60 for v in S), S == {60})
    return next((str(i) for i, v in ((3, t[2]), (1, t[0]), (2, t[1])) if v), '4')
