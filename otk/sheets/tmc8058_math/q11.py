"""ข้อ 11 — (39 · 60 + 91 − 19 + 41 · 52)/80 = 4544/80 = 56.8.

``check`` corrects one mark in a full list of marks; wrong is the mark written by mistake."""
PARAMS = {'wrong': 19}
ANSWER = 56.8
VARIANTS = [{'wrong': 51}]


def solve(wrong=19):
    return (39 * 60 + 41 * 52 + 91 - wrong) / 80


def check(wrong=19):
    rest = (39 * 60 - wrong) / 38
    marks = [wrong] + [rest] * 38 + [52] * 41
    assert abs(sum(marks[:39]) / 39 - 60) < 1e-9
    marks[0] = 91
    return round(sum(marks) / 80, 9)
